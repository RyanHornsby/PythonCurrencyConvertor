import exchange_rates
from currency_symbols import CurrencySymbols as CS

def convertCurrency(amount, fromCC, toCC):
    ## Sanitizes inputs
    try:
        amount = float(amount)
    except ValueError:
        return f"Unable to convert non-numeric input of: \"{amount}\"."
    fromCC = str(fromCC).lower()
    toCC = str(toCC).lower()

    ## Fetches the API call function from another file
    conversion = exchange_rates.getConversion(fromCC)
    if "Error" in conversion:
        return f"Either \"{fromCC}\" is not considered a real currency or an error with the API occurred. {conversion}."
    elif toCC not in conversion:
        return f"\"{toCC}\" is not considered a real currency."
    else:
        return f"{CS.get_symbol(fromCC) if CS.get_symbol(fromCC) else fromCC}{amount:.2f} converts to approximately {CS.get_symbol(toCC) if CS.get_symbol(toCC) else toCC+"-"}{(amount*conversion[toCC]):.2f}."

if __name__ == "__main__":
    ## Padding for output to console
    print("")
    ## Standard conversion
    print(convertCurrency(50, "GBP", "USD"))
    ## Amount as string still works, weird capitalization for CC input
    print(convertCurrency("1450", "JPY", "gBp"))
    ## Invalid amount
    print(convertCurrency("Sixty", "CAD", "USD"))
    ## Invalid fromCurrencyCode (fromCC), handles multiple decimal points for amount
    print(convertCurrency(250.5672342, "fake", "USD"))
    ## Invalid toCC
    print(convertCurrency(44.44, "GBP", "Pieces o' eight"))
    ## Valid currencies, but weird or no respective symbols in package
    print(convertCurrency(67.18, "bob", "DAI"))
    ## Showcasing how powerful the pound is against the dong
    print(convertCurrency(1, "GBP", "VND"))
