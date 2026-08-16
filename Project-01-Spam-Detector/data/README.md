# Dataset Sources

This project uses multiple SMS datasets during development and model training.

## 1. UCI SMS Spam Collection

Source:

UCI Machine Learning Repository  
SMS Spam Collection

Authors:
- Tiago Almeida
- José Hidalgo

Dataset:
https://archive.ics.uci.edu/dataset/228/sms

DOI:
https://doi.org/10.24432/C5CC84

License:
CC BY 4.0

The UCI dataset was used as the primary public SMS spam/ham dataset.
Attribution is retained according to the dataset license.

## 2. IIITD SMSAssassin Dataset

The project also used an Indian SMS spam dataset associated with the
Precog IIITD SMSAssassin project.

The dataset was used during model development experiments to improve
performance on Indian-style SMS messages.

The raw IIITD dataset is not redistributed in this repository because
a clear public redistribution license for the original messages could
not be established.

Original project/reference:
IIITD SMSAssassin

## 3. Synthetic SMS Dataset

A synthetic SMS corpus was generated specifically for experimentation
with this project.

File:

synthetic_sms_spam_ham_100000.txt

The file contains 100,000 rows before duplicate removal.

Important:
These are not 100,000 unique messages. The synthetic dataset contained
substantial duplication and was cleaned during preprocessing.

The final model was trained using the cleaned/deduplicated dataset,
not simply the raw synthetic row count.

## Data Processing

The datasets were combined, normalized, cleaned, and deduplicated
before model training.

The final cleaned dataset used for the final model contained:

- 6,156 unique SMS messages
- 4,516 ham messages
- 1,640 spam messages