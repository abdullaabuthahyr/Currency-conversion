from requests import get
from pprint import PrettyPrinter

b_url=  "https://free.currconv.com/"
api_key= "562ddaf40c95f5d58108"
printer = PrettyPrinter()

# taking currencies

def get_currencies():
    endpoint= f"api/v7/currencies?apiKey={api_key}"
    url= b_url + endpoint
    data = get(url).json()['results']

    data= list(data.items())  #converting tuples to lists
    data.sort()

    return data

def print_currencies(currencies):       #taking currencies from API with symbol
    for name, currency in currencies:
        name= currency['currencyName']
        _id= currency['id']
        symbol= currency.get("currencySymbol", "")
        print(f"{name} | {_id} | {symbol}")

def exchange_rates(currency1, currency2):
    endpoint= f"api/v7/convert?q={currency1}_{currency2}&compact=ultra&apiKey={api_key}"
    url= b_url + endpoint
    data= get(url).json()

    if len(data)==0:
        print("Invalid currency")
        return

    rate=list(data.items())[0]
    print(f"{currency1} -> {currency2} = {rate[0]}")

    return rate

def convert(currency1, currency2, amount):
    rate= exchange_rates(currency1, currency2)
    if rate is None:
        return

    try:
        amount= float(amount)
    except:
        print("Invalid amount")
        return

    converted_amount= rate * amount
    print(f"{amount}{currency1} -> {currency2} = {converted_amount}")
    return converted_amount


#data= get_currencies()
#print_currencies(data)
rate= exchange_rates("USD", "CAD")
print(rate)
