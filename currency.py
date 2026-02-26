import sys
import requests

def convert_currency(amount, from_curr, to_curr):
    url = f"https://api.frankfurter.dev/v1/latest?base={from_curr.upper()}"
    
    """ Fetches the latest exchange rates and converts 
    the amount from one currency to another.Make sure to handle
    potential errors gracefully, such as network issues or 
    invalid currency codes.
    """
    #TO DO: Implement the function to fetch exchange rates 
    # and perform conversion


def main():
   #TO DO: Implement the main function to handle user 
   # input and call convert_currency with appropriate 
   # arguments. Handle user input errors gracefully.
   # Delete the pass when your implementation is ready.
   
   pass
if __name__ == "__main__":
    main()