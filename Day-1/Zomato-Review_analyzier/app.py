import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zomato and Swiggy Restaurant Review Analyser")

st.title("Zomato and Swiggy Restaurant Review Analyser")
st.write("Please paste multiple restaurant reviews to analyze sentiment and identify pain points.")

# Function to store reviews
reviews_df = pd.DataFrame(columns=['Review'])

def analyze_reviews():
    if st.session_state.reviews is not None and len(st.session_state.reviews) > 0:
        reviews = st.session_state.reviews
        review_df = pd.DataFrame(reviews, columns=['Review'])
        
        # Analyze sentiment using Ollama
        for _, row in review_df.iterrows():
            review = row['Review']
            sentiment, rating = ollama.chat([{'role': 'user', 'content': review}])
            review_df.loc[review_df.shape[0]] = {'Review': review, 'Sentiment': sentiment, 'Rating': rating}
        
        # Identify pain points
        review_df['PainPoints'] = review_df['Review'].apply(lambda review: identify_pain_points(review))
        
        # Generate business improvement suggestions
        review_df['ImprovementSuggestion'] = review_df['PainPoints'].apply(lambda pain_points: suggest_business_improvements(pain_points))
        
        # Store the results
        store_results(review_df)
    
    else:
        st.warning("Please paste restaurant reviews to analyze.")

def identify_pain_points(review):
    # Placeholder for actual pain point identification logic
    return "Customer service is slow"

def suggest_business_improvements(pain_points):
    # Placeholder for actual business improvement suggestions
    return "Consider hiring more staff to improve response times."

def store_results(df):
    # Save the DataFrame to a CSV file
    df.to_csv('reviews_analysis.csv', index=False)
    st.success("Results saved to reviews_analysis.csv")

# Streamlit UI
st.text_input("Paste reviews here:", on_change=analyze_reviews, key='reviews')

# Display the analysis
if 'reviews_df' in st.session_state and len(st.session_state.reviews_df) > 0:
    st.write(st.session_state.reviews_df)
    st.download_button("Download Analysis", data=st.session_state.reviews_df.to_json(orient='records'), file_name='analysis.json', mime='application/json')