# GNG5125-Assignment02
Text Data Partitioning – Individual Practice
1. Objective

The objective of this assignment is to prepare a structured text dataset by partitioning digital books from Project Gutenberg into fixed-length text records. The dataset is intended for further text analysis and machine learning tasks.

2. Data Source

Three public-domain books were obtained from Project Gutenberg in plain text format:

pg43.txt

pg84.txt

pg77813.txt

All files are located in the project directory.

3. Methodology

The following steps were applied to each book:

Text Loading
Each book was loaded as raw text using Python file I/O.

Text Cleaning using Regular Expressions
Project Gutenberg headers and footers were removed using regular expressions. Whitespace was normalized to ensure clean tokenization.

Tokenization
The cleaned text was tokenized into individual words using regular expressions.

Text Partitioning
The list of words was partitioned into fixed-length segments of 100 words. Each segment represents one record.

Random Sampling
From all available partitions of each book, 200 text segments were randomly sampled.

Labeling
Each sampled text segment was labeled according to its source book:

Label a: pg43.txt

Label b: pg84.txt

Label c: pg77813.txt

Data Serialization
All records were stored in a Pandas DataFrame and serialized into a CSV file.

4. Output

The final output file is:

gutenberg_partitions.csv

The dataset contains the following columns:

text: a 100-word text segment

label: the book identifier (a, b, or c)

5. How to Run the Program

Ensure that all book files and the Python script are in the same directory.
Run the following command:

python text_partitioning.py

6. Tools and Libraries Used

Python 3

Regular Expressions (re)

Pandas
