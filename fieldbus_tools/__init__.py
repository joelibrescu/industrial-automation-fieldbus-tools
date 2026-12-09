"""Industrial Automation Insights — PLC, VFD & Instrumentation Equations."""

def scale_4_20ma(ma: float, eng_min: float, eng_max: float) -> dict:
    if ma < 3.6:
        status = "UNDERRANGE_FAULT"
    elif ma > 20.5:
        status = "OVERRANGE_FAULT"
    else:
        status = "OK"
    pct = ((ma - 4.0) / 16.0) * 100.0
    val = eng_min + ((ma - 4.0) / 16.0) * (eng_max - eng_min)
    return {"engineering_value": round(val, 4), "percent_span": round(pct, 2), "status": status}

def motor_sync_rpm_and_slip(freq_hz: float, poles: int, actual_rpm: float) -> dict:
    if poles <= 0 or poles % 2 != 0:
        raise ValueError("Poles must be a positive even integer")
    sync_rpm = (120.0 * freq_hz) / poles
    slip_pct = ((sync_rpm - actual_rpm) / sync_rpm) * 100.0
    return {"sync_rpm": round(sync_rpm, 2), "slip_percent": round(slip_pct, 2)}

def vfd_braking_resistor(vdc_bus: float, peak_brake_kw: float, duty_cycle: float = 0.2) -> dict:
    p_peak_w = peak_brake_kw * 1000.0
    r_min_ohm = (vdc_bus ** 2) / p_peak_w
    p_cont_w = p_peak_w * duty_cycle
    return {"r_min_ohm": round(r_min_ohm, 2), "continuous_watts": round(p_cont_w, 1)}
