# src/aqi_calculator.py

def calculate_sub_index(Cp, BP_Lo, BP_Hi, I_Lo, I_Hi):
    return ((I_Hi - I_Lo) / (BP_Hi - BP_Lo)) * (Cp - BP_Lo) + I_Lo


def get_sub_index(cp, breakpoints):
    for (bp_lo, bp_hi, i_lo, i_hi) in breakpoints:
        if bp_lo <= cp <= bp_hi:
            return round(calculate_sub_index(cp, bp_lo, bp_hi, i_lo, i_hi))

    if cp < breakpoints[0][0]:
        return 0
    return 500


# ----------- Breakpoints (CPCB-like) -----------

def bp_pm25():
    return [
        (0, 30, 0, 50),
        (31, 60, 51, 100),
        (61, 90, 101, 200),
        (91, 120, 201, 300),
        (121, 250, 301, 400),
        (251, 500, 401, 500),
    ]


def bp_pm10():
    return [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 250, 101, 200),
        (251, 350, 201, 300),
        (351, 430, 301, 400),
        (431, 600, 401, 500),
    ]


def bp_no2():
    return [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 180, 101, 200),
        (181, 280, 201, 300),
        (281, 400, 301, 400),
        (401, 1000, 401, 500),
    ]


def bp_so2():
    return [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 380, 101, 200),
        (381, 800, 201, 300),
        (801, 1600, 301, 400),
        (1601, 2000, 401, 500),
    ]


def bp_o3():
    return [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 168, 101, 200),
        (169, 208, 201, 300),
        (209, 748, 301, 400),
        (749, 1000, 401, 500),
    ]


def bp_co():
    return [
        (0, 1.0, 0, 50),
        (1.1, 2.0, 51, 100),
        (2.1, 10.0, 101, 200),
        (10.1, 17.0, 201, 300),
        (17.1, 34.0, 301, 400),
        (34.1, 50.0, 401, 500),
    ]


def calculate_aqi(pm25, pm10, co, no2, so2, o3):
    si_pm25 = get_sub_index(pm25, bp_pm25())
    si_pm10 = get_sub_index(pm10, bp_pm10())
    si_co = get_sub_index(co, bp_co())
    si_no2 = get_sub_index(no2, bp_no2())
    si_so2 = get_sub_index(so2, bp_so2())
    si_o3 = get_sub_index(o3, bp_o3())

    sub_indexes = {
        "PM2.5": si_pm25,
        "PM10": si_pm10,
        "CO": si_co,
        "NO2": si_no2,
        "SO2": si_so2,
        "O3": si_o3,
    }

    final_aqi = max(sub_indexes.values())
    return final_aqi, sub_indexes
