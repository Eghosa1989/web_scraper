from bs4 import BeautifulSoup
from selenium import webdriver
import csv

#set up the webdriver
driver = webdriver.Chrome()

try:
    #fetch the webpage content 
    page_url ='https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401'

    #get the webpage
    driver.get(page_url)

    #tell the driver to wait to retrieve the content
    driver.implicitly_wait(10) 

    #get the page source adter Js execution
    page_source = driver.page_source

    #parse the HTML using BeautifulSoup
    soup = BeautifulSoup(page_source, 'html.parser')   

    #exteract specific data
    table  = soup.find(id = 'simpleTable')

    if table:
        #extract column headers
        headers = [th.get_text().strip() for th in table.find_all('th')]
        
        #extract the rows data
        rows = []
        for tr in table.find_all('tr'):
            row = [td.get_text().strip() for td in tr.find_all('td')]
            if row:
                rows.append(row)
        
        print("Headers:", headers)
        print("Rows:", rows)

        # Define the headers for the first column
        header_tuple = (
            'All items',
            'Food',
            'Shelter',
            'Household operation, furnishings and equipment',
            'Clothing and footwear',
            'Transportation',
            'Gasoline',
            'Health and personal care',
            'Recreation, education and reading',
            'Alcoholic beverages and tobacco products',
            'All-items excluding food and energy',
            'All-items excluding energy',
            'Energy',
            'Goods',
            'Services'
        )

        #Write the data to csv(comma seprates value file)
        with open('data.csv', 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Prepare and write the final header row for the CSV
            csv_header = ['Category'] + headers[2:]
            writer.writerow(csv_header)
            
            # Combine the new category header with each data row and write to the file
            for i, row_data in enumerate(rows):
                if i < len(header_tuple):
                    row_to_write = [header_tuple[i]] + row_data
                    writer.writerow(row_to_write)
                    
            print("Data is successfully saved to csv file.")
    else:
        print('Table not found in the webpage')

finally:
    # Close the driver
    driver.quit()