import math

def aisc360_beam_check(w_kip_ft: float, L_ft: float, Sx_in3: float, Ix_in4: float, Fy_ksi: float = 50.0, E_ksi: float = 29000.0):
    M_max_kip_ft = (w_kip_ft * (L_ft ** 2)) / 8.0
    M_max_kip_in = M_max_kip_ft * 12.0
    fb_ksi = M_max_kip_in / Sx_in3
    Fb_allow_ksi = 0.66 * Fy_ksi
    delta_in = (5.0 * (w_kip_ft / 12.0) * ((L_ft * 12.0) ** 4)) / (384.0 * E_ksi * Ix_in4)
    delta_allow_in = (L_ft * 12.0) / 360.0
    dcr_bending = fb_ksi / Fb_allow_ksi
    dcr_defl = delta_in / delta_allow_in
    return {
        "M_max_kip_ft": round(M_max_kip_ft, 6),
        "fb_ksi": round(fb_ksi, 6),
        "dcr_bending": round(dcr_bending, 6),
        "delta_in": round(delta_in, 6),
        "delta_allow_in": round(delta_allow_in, 6),
        "dcr_defl": round(dcr_defl, 6),
        "pass": (dcr_bending <= 1.0) and (dcr_defl <= 1.0),
    }

def nec_cumulative_vd_check(feeder_vd_pct: float, branch_vd_pct: float, ambient_c: float = 30.0):
    total_vd_pct = feeder_vd_pct + branch_vd_pct
    derate_75c = math.sqrt(max(0.0, (75.0 - ambient_c) / 45.0)) if ambient_c > 30.0 else 1.0
    return {
        "total_vd_pct": round(total_vd_pct, 6),
        "nec_5pct_pass": total_vd_pct <= 5.0,
        "derate_75c": round(derate_75c, 6),
    }

def terzaghi_oc_nc_settlement_mm(H_m: float, e0: float, Cr: float, Cc: float, sigma0_kpa: float, sigmap_kpa: float, dsigma_kpa: float):
    sigma_f = sigma0_kpa + dsigma_kpa
    if sigma_f <= sigmap_kpa:
        s_m = (Cr * H_m / (1.0 + e0)) * math.log10(sigma_f / sigma0_kpa)
    else:
        s_oc = (Cr * H_m / (1.0 + e0)) * math.log10(sigmap_kpa / sigma0_kpa) if sigmap_kpa > sigma0_kpa else 0.0
        s_nc = (Cc * H_m / (1.0 + e0)) * math.log10(sigma_f / sigmap_kpa)
        s_m = s_oc + s_nc
    s_mm = s_m * 1000.0
    return {"sigma_f_kpa": round(sigma_f, 4), "settlement_mm": round(s_mm, 6), "pass_25mm": s_mm <= 25.0}

def discrete_takeoff_units(total_qty: float, unit_capacity: float):
    return int(math.ceil((total_qty - 1e-12) / unit_capacity))