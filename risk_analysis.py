def risk_level(difference):

    if difference > 50:

        return "HIGH RISK"

    elif difference > 20:

        return "MEDIUM RISK"

    else:

        return "LOW RISK"