#!/usr/bin/env python
# coding: utf-8

# In[1]:


from datetime import datetime, timedelta

def calculate_mars_mahadasha(formation_date):
    """
    Calculate Mars Mahadasha period for any country
    Based on Vimshottari Dasha system (120-year cycle)
    """
    # Vimshottari Dasha sequence and periods (in years)
    dasha_sequence = [
        ('Ketu', 7), ('Venus', 20), ('Sun', 6), ('Moon', 10), 
        ('Mars', 7), ('Rahu', 18), ('Jupiter', 16), ('Saturn', 19), ('Mercury', 17)
    ]
    
    formation = datetime.strptime(formation_date, '%Y-%m-%d')
    years_since_formation = (datetime.now() - formation).days / 365.25
    
    # Find current position in 120-year cycle
    cycle_position = years_since_formation % 120
    
    # Calculate Mars Mahadasha period
    cumulative_years = 0
    for planet, period in dasha_sequence:
        if planet == 'Mars':
            mars_start_years = cumulative_years
            mars_end_years = cumulative_years + period
            
            mars_start_date = formation + timedelta(days=mars_start_years * 365.25)
            mars_end_date = formation + timedelta(days=mars_end_years * 365.25)
            
            return {
                'country_formation': formation_date,
                'mars_start': mars_start_date.strftime('%b %Y'),
                'mars_end': mars_end_date.strftime('%b %Y'),
                'mars_period': f"{mars_start_date.strftime('%b %Y')} - {mars_end_date.strftime('%b %Y')}",
                'years_duration': period
            }
        cumulative_years += period
    
    return None

# Example usage:
print("MARS MAHADASHA CALCULATOR")
print("=" * 50)

countries = {
    'USA': '1776-07-04',
    'India': '1947-08-15',
    'China (PRC)': '1949-10-01',
    'Israel': '1948-05-14'
}

for country, date in countries.items():
    result = calculate_mars_mahadasha(date)
    if result:
        print(f"{country:<12}: {result['mars_period']}")


# In[ ]:




