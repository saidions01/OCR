import ollama
import json
import re
import pandas as pd
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- Step 1: Analyze the image ---
image_path = r'./pics/Receipt.jpg'  # Update path if needed

print(" Analyzing image with Llama3.2-Vision...")
response = ollama.chat(
    model="llava-phi3:latest",
    messages=[{
        "role": "user",
        "content": "Extract all data from this receipt image.",
        "images": [image_path]
    }]
)

cleaned_text = response['message']['content'].strip()
print("\n Extracted text:")
print(cleaned_text)

# --- Step 2: Extract JSON ---
def get_response(response):
    template = """
    Extract the following receipt details from the provided text and return them as a JSON object:
    - Company
    - Bill To (Name, Address)
    - Ship To (Name, Address)
    - Receipt Number
    - Date
    - P.O. Number
    - Items (Description, Quantity, Unit Price, Total)
    - Subtotal
    - Sales Tax
    - Total
    - Payment Instructions (Bank Transfer, Paypal email)
    - Terms & Conditions

    Input:
    {response}

    Return only JSON.
    """
    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOllama(model="llava-phi3:latest", temperature=0)
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"response": response})

print("\n Structuring data as JSON...")
result = get_response(cleaned_text)

# Try to extract JSON
json_match = re.search(r"\{.*\}", result, re.DOTALL)
if json_match:
    json_text = json_match.group(0)
    try:
        parsed_data = json.loads(json_text)
    except json.JSONDecodeError as e:
        print("Error decoding JSON:", e)
        parsed_data = {}
else:
    print("No JSON object could be extracted from the output.")
    parsed_data = {}

# --- Step 3: Convert to DataFrame ---
if 'Items' in parsed_data:
    items_df = pd.DataFrame(parsed_data['Items'])
    
    receipt_details = {
        "Company": parsed_data.get('Company', ''),
        "Bill To": f"{parsed_data.get('Bill To', {}).get('Name', '')}, {parsed_data.get('Bill To', {}).get('Address', '')}",
        "Receipt Number": parsed_data.get('Receipt Number', ''),
        "Date": parsed_data.get('Date', ''),
        "Subtotal": parsed_data.get('Subtotal', ''),
        "Tax": parsed_data.get('Sales Tax', ''),
        "Total": parsed_data.get('Total', ''),
        "Payment Method": parsed_data.get('Payment Instructions', {}).get('Method', '')
    }

    for key, value in receipt_details.items():
        items_df[key] = value

    print("\n Final DataFrame:")
    print(items_df)

    items_df.to_csv("receipt_data.csv", index=False)
    print("\n Saved to receipt_data.csv")
else:
    print("\n 'Items' field not found in JSON. Here is the parsed data:")
    print(json.dumps(parsed_data, indent=2))
