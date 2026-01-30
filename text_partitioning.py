"""
Text Data Partitioning – GNG5125 Assignment 2

This program:
1. Loads multiple Project Gutenberg books
2. Cleans Gutenberg headers and footers using Regular Expressions
3. Tokenizes text into words
4. Partitions text into fixed-length segments of 100 words
5. Randomly samples 200 partitions per book
6. Labels each partition according to its source book
7. Serializes the final dataset using Pandas

Author: Mingtao Li
"""

import re
import random
import pandas as pd
from pathlib import Path


def load_text(file_path):
    """
    Load raw text from a Gutenberg .txt file.

    Parameters
    ----------
    file_path : Path
        Path to the text file.

    Returns
    -------
    str
        Raw text content.
    """
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def clean_gutenberg_text(text):
    """
    Remove Project Gutenberg header and footer using Regular Expressions.

    Parameters
    ----------
    text : str
        Raw Gutenberg text.

    Returns
    -------
    str
        Cleaned main body text.
    """
    start_pattern = r"\*\*\* START OF THIS PROJECT GUTENBERG EBOOK .*?\*\*\*"
    end_pattern = r"\*\*\* END OF THIS PROJECT GUTENBERG EBOOK .*?\*\*\*"

    start_match = re.search(start_pattern, text, re.DOTALL | re.IGNORECASE)
    end_match = re.search(end_pattern, text, re.DOTALL | re.IGNORECASE)

    if start_match and end_match:
        text = text[start_match.end():end_match.start()]

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize(text):
    """
    Tokenize text into words using Regular Expressions.

    Parameters
    ----------
    text : str

    Returns
    -------
    list
        List of word tokens.
    """
    return re.findall(r"\b\w+\b", text.lower())


def partition_words(words, partition_size=100):
    """
    Partition a list of words into fixed-size chunks.

    Parameters
    ----------
    words : list
        List of word tokens.
    partition_size : int
        Number of words per partition.

    Returns
    -------
    list
        List of text partitions (strings).
    """
    partitions = []
    for i in range(0, len(words) - partition_size + 1, partition_size):
        chunk = words[i:i + partition_size]
        partitions.append(" ".join(chunk))
    return partitions


def sample_partitions(partitions, n_samples=200):
    """
    Randomly sample a fixed number of partitions.

    Parameters
    ----------
    partitions : list
        All available partitions.
    n_samples : int
        Number of samples to draw.

    Returns
    -------
    list
        Randomly sampled partitions.
    """
    if len(partitions) < n_samples:
        raise ValueError("Not enough partitions to sample from.")
    return random.sample(partitions, n_samples)


def process_book(file_path, label):
    """
    Process a single Gutenberg book end-to-end.

    Parameters
    ----------
    file_path : Path
        Path to the Gutenberg text file.
    label : str
        Label assigned to this book (e.g., 'a', 'b', 'c').

    Returns
    -------
    list of dict
        List of records with text and label.
    """
    raw_text = load_text(file_path)
    clean_text = clean_gutenberg_text(raw_text)
    words = tokenize(clean_text)
    partitions = partition_words(words, partition_size=100)
    sampled = sample_partitions(partitions, n_samples=200)

    records = []
    for segment in sampled:
        records.append({
            "text": segment,
            "label": label
        })
    return records


def main():
    """
    Main execution function.
    """
    random.seed(42)  # for reproducibility

    # Map books to labels
    books = {
        "pg43.txt": "a",
        "pg84.txt": "b",
        "pg77813.txt": "c"
    }

    all_records = []

    for filename, label in books.items():
        path = Path(filename)
        records = process_book(path, label)
        all_records.extend(records)

    # Create DataFrame
    df = pd.DataFrame(all_records)

    # Serialize dataset
    df.to_csv("gutenberg_partitions.csv", index=False)

    print("Dataset created successfully.")
    print(df.head())


if __name__ == "__main__":
    main()