import datetime as dt
from zoneinfo import ZoneInfo
import streamlit as st

st.set_page_config(page_title='Running Advent Calendar 🎄', page_icon='🎄', layout='centered')

YEAR = 2026
try:
    distances = [4, 20, 10, 17, 13, 2, 24,
        6, 21, 9, 18, 12, 1, 23,
        7, 22, 8, 19, 11, 3, 16,
        14, 15, 5]
except (KeyError, FileNotFoundError):
    st.error('Calendar not configured. Add distances to Streamlit secrets.')
    st.stop()

if len(distances) != 24 or sorted(distances) != list(range(1, 25)):
    st.error('The calendar must contain each distance from 1 to 24 exactly once.')
    st.stop()

today = dt.datetime.now(ZoneInfo('Europe/Dublin')).date()
first = dt.date(YEAR, 12, 1)
last = dt.date(YEAR, 12, 24)
unlocked = max(0, min(24, (today - first).days + 1))

st.markdown('''<style>
.block-container {max-width: 760px; padding-top: 2rem;}
h1 {text-align: center;}
.stButton button {min-height: 65px; width: 100%; font-size: 1.15rem; font-weight: 700; border-radius: 12px;}
</style>''', unsafe_allow_html=True)
st.title('🎄 Running Advent Calendar 🎄')
st.markdown('#### 24 days · 24 distances · 300 km')
st.write('Open a door each day to reveal your distance. Walk or split the runs in two if necessary, just get it done!')

if unlocked == 0:
    st.info('The first door unlocks on 1 December 2026 (Irish time).')
elif today > last:
    st.success('All 24 doors are now unlocked!')
else:
    st.success(f'Day {unlocked} is unlocked!')

st.subheader('Your calendar')
for start in range(0, 24, 4):
    cols = st.columns(4)
    for offset, col in enumerate(cols):
        day = start + offset + 1
        with col:
            if day <= unlocked:
                if st.button(f'🎁 Day {day}', key=f'door_{day}'):
                    st.session_state['selected_day'] = day
            else:
                st.button(f'🔒 Day {day}', key=f'locked_{day}', disabled=True)

# Optional early reveal for tomorrow
if first <= today < last:
    tomorrow_day = unlocked + 1

    st.markdown("---")
    st.subheader("Plan tomorrow's run")

    st.write(
        "Need to organise your day? "
        "You can reveal tomorrow's distance early."
    )

    if st.button(
        "Reveal tomorrow's distance...",
        key="early_reveal"
    ):
        st.session_state["show_tomorrow"] = True

    if st.session_state.get("show_tomorrow", False):
        st.metric(
            f"Day {tomorrow_day} distance",
            f"{distances[tomorrow_day - 1]} km"
        )


selected = st.session_state.get('selected_day')
if selected and selected <= unlocked:
    st.markdown('---')
    st.metric(f'🎉 Day {selected} distance', f'{distances[selected - 1]} km')

st.markdown('---')
st.subheader('Challenge progress')
if unlocked:
    revealed_km = sum(distances[:unlocked])
    st.metric('Kilometres revealed', f'{revealed_km} / 300 km')
    st.progress(revealed_km / 300)
    st.caption(f'{unlocked} of 24 doors unlocked. This tracks revealed distances, not completed workouts.')
else:
    st.metric('Kilometres revealed', '0 / 300 km')
    st.progress(0.0)