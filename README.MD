
**General**
This is a set of two python scripts that can convert your .pdf, .txt or .docx file to a Base64 file. It will write it in .txt file for easy copying.
As example there is example.txt, which has been encoded to exampleBASE64.txt and can be redecoded in a txt file. 
IT ONLY WORKS if the initial and final file were of the same type, so please don't decode an originally txt file into a docx file. Dat gaat falikeant mis.

So the possibilities are:
pdf -> base64 -> pdf
txt -> base64 -> txt
docx -> base64 -> docx

**Example execution**
Open cmd in the folder where you have the scripts stored.

You can call the program with:
python PdfDocxTxtToBase64.py
then it asks for your input, so fill in "example.txt"
then it asks how you want to name your output, for example "exampleBase64.txt"

The other way around you can do the following
You can call the program with:
python Base64ToPdfDocxTxt.py
then it asks for your input, so fill in "exampleBase64.txt"
then it asks how you want to name your output, for example "exampledecoded.txt"

et voilà, you have your txt file back.


**Error Handling**
Error handling has been included to indicate that filepaths are incorrect.