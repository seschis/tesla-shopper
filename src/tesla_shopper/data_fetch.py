#!/usr/bin/env python3

import requests
import json
from models import TeslaInventoryResults
import pickle
import os.path
from datetime import datetime

class TeslaInventoryFetcher:
    # Define the base URL for the inventory API
    BASEURL = "https://www.tesla.com/inventory/api/v4/inventory-results"
    # Define headers, including a User-Agent to mimic a browser. Seems to be important for the api to respond correctly
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
        'Accept':"*/*",
        #"Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "en-US,en;q=0.9",
        "Priority":"u=0, i",
        "sec-ch-ua": '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "macOS",
        "sec-fetch-dest":"document",
        "sec-fetch-mode":"navigate",
        "sec-fetch-site":"none",
        "sec-fetch-user":"?1",
        "upgrade-insecure-requests":"1",
    }

    COOKIEJAR = 'tesla-inventory-cookiejar.bin'
    QUERYDATA= 'querydata.json'

    def __init__(self):
        self.timeout = 10
        self.verify_tls_cert=False
        # all cookies received will be stored in the session object
        self.session = requests.Session()

        with open(self.QUERYDATA, "r") as f:
            self.query_params = json.load(f)

        if not os.path.exists(self.COOKIEJAR):
            return
        
        print("loading cookies from cookie jar")
        with open(self.COOKIEJAR, 'rb') as f:
            self.session.cookies.update(pickle.load(f))
        print(f"loaded {len(self.session.cookies)} cookies")

    def get_listings(self)->TeslaInventoryResults:
        # Convert the query parameters to a JSON string
        json_query = json.dumps(self.query_params)
        # Construct the full URL with the JSON query
        url = f"{self.BASEURL}?query={json_query}"


        # Make the GET request to the API
        response = self.session.get(url, headers=self.HEADERS, timeout=self.timeout, verify=self.verify_tls_cert)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # # Parse the JSON response
        inventory_data = response.json()

        # # Process the inventory data (e.g., print total matches found)
        print(f"Total matches found: {inventory_data.get('total_matches_found', 'N/A')}")
        with open(self.COOKIEJAR, 'wb') as f:
            pickle.dump(self.session.cookies, f)
        # You can access other details like 'results' for individual vehicle information
        # print(inventory_data.get('results'))
        with open("dumpfile.json", "w") as f:
            f.write(response.text)
        return TeslaInventoryResults.model_validate_json(response.text)



def main():

    now = datetime.now()
    client = TeslaInventoryFetcher()
    results = client.get_listings()
    print(f"results obj: {results.total_matches_found}")

    for i, car in enumerate(results.results, 1):
        print(f"[{i}] {car.VIN} {car.TrimCode} {car.TrimName} {car.Price} {car.PriceAdjustmentUsed} {car.PurchasePrice} {car.TotalPrice} {car.InventoryPrice}")


if __name__ == '__main__':
    main()