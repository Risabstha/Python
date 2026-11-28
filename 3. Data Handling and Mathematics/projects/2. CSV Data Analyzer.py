
import pandas as pd

contacts = pd.read_csv('sample_contacts.csv')
cleaned_contacts = contacts.dropna(subset=['Phone Number'])         #* Remove rows with missing phone numbers

average_age = cleaned_contacts['Age'].mean()                        #* Calculate the average age of contacts with phone numbers
                                                                    #* cleaned_contacts['Age'] is a pandas Series, and .mean() calculates its average.
cleaned_contacts.to_csv('sample_contacts_cleaned.csv', index=False) #* Save the cleaned contacts to a new CSV file

print(cleaned_contacts)
print(f'Average age (contacts with phone numbers): {average_age:.1f}')