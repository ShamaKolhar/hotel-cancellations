# Hotel Booking Cancellations

More than a third of hotel bookings never turn into a stay. This project looks at which bookings cancel, how much money that costs, and what a hotel could realistically do about it.

The data is the [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) dataset: about 119,000 bookings from two hotels in Portugal (one in a city, one a resort), with arrivals between July 2015 and August 2017. It was originally published by Antonio, Almeida & Nunes (2019) in *Data in Brief*.

Cleaning and analysis are done in Python (pandas, matplotlib), with a dashboard built in Power BI.

![Power BI dashboard](reports/figures/dashboard.png)

## Key findings

**37.3% of bookings were cancelled or ended in a no-show.** Those bookings were worth €16.7M, which is 39% of all the revenue the hotels had booked. The city hotel was hit harder (41.9% cancelled) than the resort (28.0%).

**The further ahead people book, the more likely they are to cancel.** Only about 1 in 10 bookings made within a week of arrival were cancelled. For bookings made more than a year ahead, it was about 2 in 3, with the rate climbing steadily in between.

![Cancellations rise with lead time](reports/figures/lead_time.png)

**Online travel agents cost the hotels the most money.** Group bookings cancel more often (61%), but online agent bookings are far more common and usually worth more, so their cancellations added up to €10.2M, around 61% of everything lost.

![Revenue lost by segment](reports/figures/revenue_lost_by_segment.png)

**A deposit on long-lead bookings would likely pay for itself.** Asking for the first night as a deposit on bookings made more than 90 days ahead would have kept between €0.45M and €1.58M over the two years, depending on how many guests it put off. It stays worthwhile as long as fewer than about 14% of those guests book elsewhere instead.

The findings and recommendations are written up in a short memo: [`reports/recommendations_memo.md`](reports/recommendations_memo.md)

## Approach

**Cleaning** ([`src/01_clean.py`](src/01_clean.py))
The `agent` and `company` columns were mostly empty IDs, but an empty value carried meaning (no agent involved, or not a company booking), so both became simple yes/no flags. Missing countries and child counts were filled, and 832 bookings that couldn't be real were removed: no guests, no nights, a negative price, one €5,400-a-night rate that was clearly a typo, and a handful with no booking channel. New columns were added for total nights, revenue per booking, arrival date and lead-time bands.

**Analysis** ([`notebooks/01_analysis.ipynb`](notebooks/01_analysis.ipynb))
Cancellation rates and lost revenue are compared across hotels, lead times, booking channels and deposit types. Since there's no way to know from the data how guests would react to a deposit, the policy estimate tests a few scenarios and works out a break-even point rather than relying on a single guess.

**Dashboard** ([`powerbi/`](powerbi/))
A one-page Power BI report with the headline numbers, the main charts, a monthly trend and a filter to compare the two hotels. The DAX measures are saved as plain text in [`powerbi/measures.dax`](powerbi/measures.dax), so they can be read without Power BI.

## Things to keep in mind

- **One result didn't add up.** Bookings with a non-refundable deposit were cancelled 99% of the time, the opposite of what a deposit should do. Almost all of them came from Portugal through group or agency channels and were booked about six months ahead. That points to a quirk in how those bookings were recorded rather than real guest behaviour, so it's flagged rather than used to draw conclusions.
- **Revenue is an estimate.** It's the nightly rate multiplied by the number of nights, so it leaves out extras and any cancellation fees already charged.
- **The deposit estimate rests on an assumption** about how many guests it would put off. A sensible next step would be to trial it on one booking channel and measure the real effect.

## Running it

```bash
pip install -r requirements.txt
python src/01_clean.py
```

This creates the cleaned file in `data/processed/`. From there, open `notebooks/01_analysis.ipynb`, or `powerbi/hotel_cancellations.pbix` in Power BI Desktop.

```
data/raw/          original dataset
data/processed/    cleaned data (created by the script, not committed)
src/               cleaning script
notebooks/         exploration and analysis
reports/           memo and charts
powerbi/           dashboard and DAX measures
```