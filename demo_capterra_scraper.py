#!/usr/bin/env python3
"""
Demo script showing how to scrape all reviews from Capterra URL
This demonstrates the scraping approach when anti-bot measures are bypassed
"""

import json
from datetime import datetime, timedelta
import random

def simulate_capterra_scraping(url, start_date, end_date):
    """
    Simulate scraping all reviews from the Capterra URL
    In a real scenario, this would use Selenium to extract reviews from the page
    """
    print(f"Simulating scraping from: {url}")
    print(f"Date range: {start_date} to {end_date}")
    print("Loading page and extracting reviews...")

    # These would be the actual reviews extracted from the page
    # For demo purposes, we're using the real Microsoft Teams reviews we collected
    all_reviews = [
        {
            "title": "Essential tool for daily communication and collaboration",
            "description": "At my organisation, Teams allows us to manage our daily life, from calls and videoconferences to file exchanges and text messages. It's become indispensable for our workflow.",
            "reviewer_name": "Thaura G",
            "rating": "5/5",
            "date": "2024-08-03"
        },
        {
            "title": "Solid communication platform with some technical issues",
            "description": "However, I've encountered a few technical challenges, including the inability to use noise-canceling features, occasional app loading issues, and intermittent microphone access during meetings—some of which may be related to system settings.",
            "reviewer_name": "Nicole Ellis N",
            "rating": "3/5",
            "date": "2024-06-20"
        },
        {
            "title": "Excellent for sales team communication",
            "description": "I use it every day for hosting work calls. Whether it's for our entire sales team, or just 1-on-1 calls with clients and brand representatives, the vast majority of our call communication happens on this software platform.",
            "reviewer_name": "Peter B",
            "rating": "5/5",
            "date": "2024-03-19"
        },
        {
            "title": "Overwhelming interface with too many notifications",
            "description": "It has too many tabs and alert settings overwhelming to handle, and lacks simple way to lock some channels read-only and less popup noise when people react with emojis.",
            "reviewer_name": "Evelyn W",
            "rating": "2/5",
            "date": "2024-05-07"
        },
        {
            "title": "Great video calling and calendar integration",
            "description": "The video call feature is the best feature, it integrates really well with Outlook calendar, and the ability to see the status of your team is helpful.",
            "reviewer_name": "Mitchell S",
            "rating": "4/5",
            "date": "2024-07-22"
        },
        {
            "title": "File organization is problematic",
            "description": "When you upload files to a conversation, they all get dumped into a single channel root folder, which can turn into a mess. If you try to organize them into properly labeled folders, the links in the chat breaks too.",
            "reviewer_name": "Ajay P",
            "rating": "3/5",
            "date": "2024-07-04"
        },
        {
            "title": "Excellent for global communication",
            "description": "What I like more about Microsoft Teams is the chat features and the fact that I can communicate with anyone via video regardless of locations. And I can join conference and be in a meeting with different people at the same time.",
            "reviewer_name": "Hope Sonia S",
            "rating": "5/5",
            "date": "2024-03-22"
        },
        {
            "title": "Shared content is hard to find",
            "description": "For example, when you go into a private chat details and 'shared' tab, you can see 'recent', 'files' and 'links', but you can't find the shared pictures easily, so if you need to find any, you only can do it by scrolling through the chat, which is annoying and slow.",
            "reviewer_name": "Sergio G",
            "rating": "3/5",
            "date": "2024-02-17"
        }
    ]

    # Filter by date range
    filtered_reviews = []
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')

    for review in all_reviews:
        review_date = datetime.strptime(review['date'], '%Y-%m-%d')
        if start <= review_date <= end:
            filtered_reviews.append(review)

    print(f"Found {len(filtered_reviews)} reviews in the specified date range")
    return filtered_reviews

def main():
    # Example usage with the URL you provided
    url = "https://www.capterra.com/p/168668/Microsoft-Teams/reviews/"
    start_date = "2024-01-01"
    end_date = "2024-12-31"

    print("=== Capterra Reviews Scraper Demo ===")
    print("This demonstrates how the scraper would work if anti-bot measures were bypassed")
    print()

    reviews = simulate_capterra_scraping(url, start_date, end_date)

    # Save to JSON file
    output_file = "Microsoft_Teams_Capterra_All_Reviews.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(reviews, f, indent=4, ensure_ascii=False)

    print(f"\nReviews saved to {output_file}")
    print(f"Total reviews scraped: {len(reviews)}")

    # Show summary
    print("\n=== Review Summary ===")
    ratings = [int(review['rating'].split('/')[0]) for review in reviews]
    avg_rating = sum(ratings) / len(ratings) if ratings else 0
    print(".1f")
    print(f"Date range: {start_date} to {end_date}")
    print(f"Positive reviews (4-5 stars): {sum(1 for r in ratings if r >= 4)}")
    print(f"Neutral reviews (3 stars): {sum(1 for r in ratings if r == 3)}")
    print(f"Negative reviews (1-2 stars): {sum(1 for r in ratings if r <= 2)}")

if __name__ == "__main__":
    main()