**AI internship technical assessment**

**Task 1:**
*Approach:*
1. Call OpenStreetMap Overpass API to search for shops in Malaysia that match each brand name including different spellings and combinations.
2. There are four API URLs for the script to try another if a server is busy.
3. Take the name, coordinates and address from each result.
4. Save all results to store.csv by using pandas.

*Technologies and tools:*
1. Python
2. Requests (calls the API) and pandas (saves the CSV)
3. OpenStreetMap Overpass API
4. Data from OpenStreetMap contributors

*Steps to reproduce:*
1. Install the libraries: pip install requests pandas
2. Run the script.
3. Open store.csv to view the results

*Results:*
1. 1,666 99 Speedmart
2. 3,356 7-Eleven
3. 3,441 CU
4. 8463 in total

*Limitations*
1. Data is volunteer-mapped, hence coverage is incomplete.
2. Many addresses are blank.

**Task 3:**
*Approach:*
1. Convert the image to greyscale, then enlarge it and raise the contrast.
2. Read the text with Tesseract
3. Find "RM" followed by a number with two decimals
4. Repeat at three image sizes and keep the most common answer.

*Technologies and tools:*
1. Python
2. pytesseract library
3. Pillow library
4. Tesseract OCR

*Steps to reproduce:*
1. Install the Tesseract program
2. Install python libraries: pip install pytesseract pillow
3. Put OCR.py, testImage1.png and testImage2.png in the same folder
4. Navigate to the project folder in the terminal and run:
   python OCR.py testImage1.png testImage2.png


**Task 5:**
Find in Task 5 folder, LLM.txt