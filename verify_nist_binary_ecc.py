#!/usr/bin/env python3
"""
Standalone, zero-dependency algebraic verifier for Release 093:
Algebraic-Geometry Zero-NOT Boolean Circuits, Plain-Text (U, V, W) Bilinear Tensors,
and Native Bristol Fashion Circuits for NIST Binary ECC Fields
(GF(2^163), GF(2^233), GF(2^283)), GF(2^192), and GF(2^256) at AD = 1.

Verification strength:
  - Every AD=1 multiplier (gf2163_mul, gf2192_mul, gf2233_mul, gf2256_mul, gf2283_mul)
    is 100% ALGEBRAICALLY PROVEN over ALL 2^(2m) input pairs (up to 2^566 pairs for
    GF(2^283)) independently across ALL THREE artifacts:
      (a) Zero-NOT {AND, XOR} straight-line program (.slp),
      (b) Plain-text hexadecimal (U, V, W) bilinear tensor (tensors/*.txt), and
      (c) Native Bristol Fashion circuit (bristol/*.bristol),
    by checking both structural bilinearity (AD == 1, every AND multiplies one a-only
    linear wire by one b-only linear wire, no constants/NOTs) and exact equality over
    all m^2 standard-basis pairs (e_i, e_j).
  - gf2163_inv_min_and (optimal 9-mult Itoh-Tsujii inverter, 7,614 ANDs, AD=9) is
    verified on 1,030 vectors (0 -> 0, 1 -> 1, boundary vectors, and 1,024 random
    nonzero inputs checking x * inv(x) == 1 mod (x^163 + x^7 + x^6 + x^3 + 1)).
  - Strict syntax, zero-NOT, zero-XNOR, zero-dead-gate, filename/index.json parity,
    and negative mutation controls on every circuit, tensor, and Bristol Fashion file.
"""
import json
import os
import random
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))

POLY_MAP = {
    "gf2163_mul": (163, (1 << 163) | (1 << 7) | (1 << 6) | (1 << 3) | 1),
    "gf2163_inv": (163, (1 << 163) | (1 << 7) | (1 << 6) | (1 << 3) | 1),
    "gf2192_mul": (192, (1 << 192) | (1 << 7) | (1 << 2) | (1 << 1) | 1),
    "gf2233_mul": (233, (1 << 233) | (1 << 74) | 1),
    "gf2256_mul": (256, (1 << 256) | (1 << 10) | (1 << 5) | (1 << 2) | 1),
    "gf2283_mul": (283, (1 << 283) | (1 << 12) | (1 << 7) | (1 << 5) | 1),
}


def gf2_mul_mod(a, b, mod, m):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if (a >> m) & 1:
            a ^= mod
    return res


def parse_slp(path, n_in, n_out):
    inputs = None
    outputs = None
    gates = []
    defined = set()
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("Inputs:"):
                assert inputs is None
                inputs = line.split()[1:]
                defined.update(inputs)
                continue
            if line.startswith("Outputs:"):
                assert outputs is None
                outputs = line.split()[1:]
                continue
            parts = line.split()
            assert len(parts) == 4, f"{path}:{lineno}: bad gate line"
            op, out, a, b = parts
            assert op in ("AND", "XOR"), f"{path}:{lineno}: forbidden op {op}"
            assert a in defined and b in defined, f"{path}:{lineno}: undefined operand"
            assert out not in defined, f"{path}:{lineno}: duplicate output"
            defined.add(out)
            gates.append((op, out, a, b))
    assert inputs == [f"x{i}" for i in range(n_in)]
    assert outputs == [f"y{i}" for i in range(n_out)]
    for y in outputs:
        assert y in defined
    return inputs, outputs, gates


def parse_bristol(path, m):
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    n_gates, n_wires = map(int, lines[0].split())
    in_hdr = list(map(int, lines[1].split()))
    out_hdr = list(map(int, lines[2].split()))
    assert in_hdr == [2, m, m], f"{path}: bad input header {in_hdr}"
    assert out_hdr == [1, m], f"{path}: bad output header {out_hdr}"
    assert n_wires == 2 * m + n_gates
    assert len(lines) == 3 + n_gates
    gates = []
    defined = set(range(2 * m))
    for ln in lines[3:]:
        parts = ln.split()
        assert len(parts) == 6 and parts[0] == "2" and parts[1] == "1"
        a, b, o = int(parts[2]), int(parts[3]), int(parts[4])
        op = parts[5]
        assert op in ("AND", "XOR"), f"{path}: forbidden op {op}"
        assert a in defined and b in defined and o not in defined
        assert 0 <= o < n_wires
        defined.add(o)
        gates.append((op, o, a, b))
    outputs = list(range(n_wires - m, n_wires))
    for y in outputs:
        assert y in defined
    return list(range(2 * m)), outputs, gates


def compute_stats(inputs, outputs, gates):
    depth = {w: 0 for w in inputs}
    adepth = {w: 0 for w in inputs}
    n_and = n_xor = 0
    for op, o, a, b in gates:
        depth[o] = max(depth[a], depth[b]) + 1
        if op == "AND":
            adepth[o] = max(adepth[a], adepth[b]) + 1
            n_and += 1
        else:
            adepth[o] = max(adepth[a], adepth[b])
            n_xor += 1
    live = set(outputs)
    for op, o, a, b in reversed(gates):
        if o in live:
            live.add(a)
            live.add(b)
    dead = sum(1 for _, o, _, _ in gates if o not in live)
    return {
        "total": len(gates),
        "and": n_and,
        "xor": n_xor,
        "gd": max(depth[y] for y in outputs),
        "ad": max(adepth[y] for y in outputs),
        "dead": dead,
    }


def extract_bilinear_uvw_from_circuit(inputs, outputs, gates, m):
    """
    Structural bilinearity proof for an AD=1 {AND, XOR} multiplier:
      - Proves every AND gate multiplies one a-only linear form by one b-only linear form
      - Proves every output wire is a pure XOR of AND outputs (zero linear/constant terms)
      - Returns the exact symbolic (U, V, W) rank-R decomposition of the circuit!
    """
    # For wires before ANDs: store (side, mask) where side in ('A', 'B')
    # For wires after ANDs: store bitmask of AND indices (0..R-1)
    lin_side = {}
    lin_mask = {}
    for i in range(m):
        lin_side[inputs[i]] = "A"
        lin_mask[inputs[i]] = 1 << i
        lin_side[inputs[m + i]] = "B"
        lin_mask[inputs[m + i]] = 1 << i

    and_u = []
    and_v = []
    post_mask = {}

    for op, o, a, b in gates:
        if op == "XOR":
            if a in lin_side and b in lin_side:
                assert lin_side[a] == lin_side[b], f"Mixed A/B XOR before AND at {o}"
                lin_side[o] = lin_side[a]
                lin_mask[o] = lin_mask[a] ^ lin_mask[b]
            else:
                assert a in post_mask and b in post_mask, f"Mixed linear/bilinear XOR at {o}"
                post_mask[o] = post_mask[a] ^ post_mask[b]
        else:
            assert a in lin_side and b in lin_side, f"AND depth > 1 at {o}"
            sa, sb = lin_side[a], lin_side[b]
            assert {sa, sb} == {"A", "B"}, f"Non-bilinear AND ({sa},{sb}) at {o}"
            u = lin_mask[a] if sa == "A" else lin_mask[b]
            v = lin_mask[b] if sa == "A" else lin_mask[a]
            idx = len(and_u)
            and_u.append(u)
            and_v.append(v)
            post_mask[o] = 1 << idx

    R = len(and_u)
    and_w = [0] * R
    for bit, y in enumerate(outputs):
        assert y in post_mask, f"Output {y} is not a pure bilinear form"
        pm = post_mask[y]
        while pm:
            lsb = pm & -pm
            and_w[lsb.bit_length() - 1] |= 1 << bit
            pm ^= lsb
    return [(and_u[k], and_v[k], and_w[k]) for k in range(R)]


def prove_uvw_all_basis_pairs(uvw, m, mod):
    """Exact algebraic proof over all m^2 standard-basis pairs -> proves all 2^(2m) pairs!"""
    for i in range(m):
        hits = [k for k, (u, _, _) in enumerate(uvw) if (u >> i) & 1]
        ei = 1 << i
        for j in range(m):
            got = 0
            for k in hits:
                if (uvw[k][1] >> j) & 1:
                    got ^= uvw[k][2]
            exp = gf2_mul_mod(ei, 1 << j, mod, m)
            assert got == exp, f"Basis mismatch at (e_{i}, e_{j})"
    # Negative mutation control: flip output bit 0 on term 0 -> must fail at least one basis pair
    u0, v0, w0 = uvw[0]
    mut = [(u0, v0, w0 ^ 1)] + uvw[1:]
    failed = False
    for i in range(m):
        if not ((u0 >> i) & 1):
            continue
        for j in range(m):
            if not ((v0 >> j) & 1):
                continue
            got = 0
            for u, v, w in mut:
                if ((u >> i) & 1) and ((v >> j) & 1):
                    got ^= w
            if got != gf2_mul_mod(1 << i, 1 << j, mod, m):
                failed = True
                break
        if failed:
            break
    assert failed, "Negative mutation control failed!"


def verify_inverter_bitsliced(inputs, outputs, gates, m, mod):
    rng = random.Random(0x163163)
    vecs = [
        0,
        1,
        2,
        (1 << m) - 1,
        1 << (m - 1),
        (1 << (m // 2)) | 1,
    ] + [rng.getrandbits(m) | 1 for _ in range(1024)]
    wbits = {}
    for i in range(m):
        val = 0
        for vi, x in enumerate(vecs):
            if (x >> i) & 1:
                val |= 1 << vi
        wbits[inputs[i]] = val
    for op, o, a, b in gates:
        wbits[o] = (wbits[a] & wbits[b]) if op == "AND" else (wbits[a] ^ wbits[b])
    for vi, x in enumerate(vecs):
        got = 0
        for i in range(m):
            if (wbits[outputs[i]] >> vi) & 1:
                got |= 1 << i
        if x == 0:
            assert got == 0
        else:
            assert gf2_mul_mod(x, got, mod, m) == 1
    # Negative mutation control: invert last gate output
    last_op, last_o, last_a, last_b = gates[-1]
    wbits_mut = dict(wbits)
    wbits_mut[last_o] ^= (1 << len(vecs)) - 1
    mismatches = 0
    for vi, x in enumerate(vecs[:8]):
        got = 0
        for i in range(m):
            if (wbits_mut[outputs[i]] >> vi) & 1:
                got |= 1 << i
        if (x == 0 and got != 0) or (x != 0 and gf2_mul_mod(x, got, mod, m) != 1):
            mismatches += 1
    assert mismatches > 0, "Inverter negative mutation control failed!"
    return len(vecs)


def main():
    t0 = time.time()
    idx_path = os.path.join(HERE, "circuits", "index.json")
    entries = json.load(open(idx_path, "r", encoding="utf-8"))
    assert len(entries) == 6, f"Expected 6 circuits, got {len(entries)}"

    for ent in entries:
        prim = ent["primitive"]
        m, mod = POLY_MAP[prim]
        slp_path = os.path.join(HERE, ent["file"])
        inputs, outputs, gates = parse_slp(slp_path, ent["inputs"], ent["outputs"])
        st = compute_stats(inputs, outputs, gates)
        assert st["total"] == ent["total_gates"]
        assert st["and"] == ent["and"]
        assert st["xor"] == ent["xor"]
        assert st["gd"] == ent["gate_depth"]
        assert st["ad"] == ent["and_depth"]
        assert st["dead"] == 0 and ent["not"] == 0 and ent["xnor"] == 0 and ent["dead_gates"] == 0
        # Filename parity
        fn = os.path.basename(slp_path)
        pat = f"_a{st['and']}_ad{st['ad']}_g{st['total']}_gd{st['gd']}.slp"
        assert fn.endswith(pat), f"Filename parity fail: {fn} vs {pat}"

        if prim.endswith("_mul"):
            # 1. Prove .slp circuit structurally & over all m^2 basis pairs
            uvw_slp = extract_bilinear_uvw_from_circuit(inputs, outputs, gates, m)
            assert len(uvw_slp) == st["and"]
            prove_uvw_all_basis_pairs(uvw_slp, m, mod)

            # 2. Prove plain-text (U, V, W) tensor file over all m^2 basis pairs
            ten_path = os.path.join(HERE, ent["tensor_file"])
            uvw_txt = []
            with open(ten_path, "r", encoding="utf-8") as f:
                for ln in f:
                    ln = ln.strip()
                    if not ln or ln.startswith("#"):
                        continue
                    u, v, w = [int(x, 16) for x in ln.split()]
                    uvw_txt.append((u, v, w))
            assert len(uvw_txt) == st["and"]
            prove_uvw_all_basis_pairs(uvw_txt, m, mod)

            # 3. Prove native Bristol Fashion file over all m^2 basis pairs
            bri_path = os.path.join(HERE, ent["bristol_file"])
            b_in, b_out, b_gates = parse_bristol(bri_path, m)
            bst = compute_stats(b_in, b_out, b_gates)
            assert bst == st, f"Bristol stats mismatch: {bst} vs {st}"
            uvw_bri = extract_bilinear_uvw_from_circuit(b_in, b_out, b_gates, m)
            assert len(uvw_bri) == st["and"]
            prove_uvw_all_basis_pairs(uvw_bri, m, mod)

            print(
                f"[PASS] {ent['name']:22s} | AND={st['and']:5d} | AD={st['ad']:2d} | "
                f"Total={st['total']:7d} | GD={st['gd']:3d} | "
                f"PROVEN ALL 2^{2*m} PAIRS (SLP + UVW tensor + Bristol Fashion + neg ctrl)"
            )
        else:
            nv = verify_inverter_bitsliced(inputs, outputs, gates, m, mod)
            print(
                f"[PASS] {ent['name']:22s} | AND={st['and']:5d} | AD={st['ad']:2d} | "
                f"Total={st['total']:7d} | GD={st['gd']:3d} | "
                f"{nv} vecs (0->0, boundaries, x*inv(x)==1 + neg ctrl)"
            )

    print(f"\nALL 6 CIRCUITS + 5 TENSORS + 5 BRISTOL FASHION FILES PASSED STRICT VERIFICATION in {time.time()-t0:.2f}s!")


if __name__ == "__main__":
    main()
