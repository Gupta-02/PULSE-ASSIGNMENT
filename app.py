import streamlit as st
import json
import time
from datetime import datetime
from scraper import scrape_g2, scrape_capterra, scrape_trustradius

st.set_page_config(page_title="Product Reviews Scraper", page_icon="🔍", layout="wide")

st.title("🔍 Product Reviews Scraper")
st.markdown("Scrape product reviews from G2, Capterra, and TrustRadius")

# Sidebar for inputs
st.sidebar.header("Scraping Parameters")

company_name = st.sidebar.text_input("Company Name", placeholder="e.g., Slack, Salesforce")

col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input("Start Date", value=datetime(2023, 1, 1))
with col2:
    end_date = st.date_input("End Date", value=datetime.now())

source = st.sidebar.selectbox(
    "Review Source",
    ["g2", "capterra", "trustradius"],
    help="Choose the platform to scrape reviews from"
)

# Main content
st.header("How it works")
st.markdown("""
This tool scrapes product reviews from three major SaaS review platforms:
- **G2**: Business software reviews and ratings
- **Capterra**: Software discovery and reviews
- **TrustRadius**: Software reviews and comparisons

Enter the company name, date range, and source above, then click "Scrape Reviews" to get started.
""")

# Scrape button
if st.sidebar.button("🚀 Scrape Reviews", type="primary"):
    if not company_name.strip():
        st.error("Please enter a company name")
    elif start_date >= end_date:
        st.error("Start date must be before end date")
    else:
        with st.spinner(f"Scraping reviews for {company_name} from {source}..."):
            progress_bar = st.progress(0)
            status_text = st.empty()

            try:
                # Convert dates to datetime objects
                start_dt = datetime.combine(start_date, datetime.min.time())
                end_dt = datetime.combine(end_date, datetime.max.time())

                status_text.text("Initializing scraper...")
                progress_bar.progress(10)

                # Call the appropriate scraper function
                if source == "g2":
                    status_text.text("Scraping from G2...")
                    reviews = scrape_g2(company_name, start_dt, end_dt)
                elif source == "capterra":
                    status_text.text("Searching Capterra and scraping reviews...")
                    reviews = scrape_capterra(company_name, start_dt, end_dt)
                elif source == "trustradius":
                    status_text.text("Scraping from TrustRadius...")
                    reviews = scrape_trustradius(company_name, start_dt, end_dt)

                progress_bar.progress(90)
                status_text.text("Processing results...")

                # Display results
                st.success(f"✅ Found {len(reviews)} reviews!")

                if reviews:
                    # Summary stats
                    st.subheader("📊 Summary")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Reviews", len(reviews))
                    with col2:
                        avg_rating = sum(float(r.get('rating', '0').split('/')[0]) for r in reviews if r.get('rating')) / len([r for r in reviews if r.get('rating')]) if any(r.get('rating') for r in reviews) else 0
                        st.metric("Average Rating", f"{avg_rating:.1f}")
                    with col3:
                        date_range = f"{start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}"
                        st.metric("Date Range", date_range)

                    # Reviews display
                    st.subheader("📝 Reviews")

                    # Download button
                    json_data = json.dumps(reviews, indent=2)
                    st.download_button(
                        label="📥 Download JSON",
                        data=json_data,
                        file_name=f"{company_name}_{source}_reviews.json",
                        mime="application/json"
                    )

                    # Display reviews
                    for i, review in enumerate(reviews, 1):
                        with st.expander(f"Review {i}: {review.get('title', 'No Title')[:50]}..."):
                            st.write(f"**Reviewer:** {review.get('reviewer_name', 'Anonymous')}")
                            st.write(f"**Date:** {review.get('date', 'Unknown')}")
                            st.write(f"**Rating:** {review.get('rating', 'Not rated')}")
                            st.write(f"**Review:** {review.get('description', 'No content')}")

                else:
                    st.warning("No reviews found for the specified criteria. Try adjusting the date range or company name.")

                progress_bar.progress(100)
                status_text.text("Complete!")

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.error("Please check your inputs and try again. Make sure Chrome browser is installed.")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit | Web scraping for educational purposes only")
st.markdown("**Note:** Scraping may take several minutes depending on the number of reviews.")