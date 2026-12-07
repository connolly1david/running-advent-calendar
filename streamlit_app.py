
import datetime as dt
from zoneinfo import ZoneInfo
import streamlit as st

st.set_page_config(
    page_title="Running Advent Calendar 🎄",
    page_icon="🎄",
    layout="centered"
)

# --------------------------------------------------
# CALENDAR CONFIGURATION
# --------------------------------------------------

YEAR = 2026

distances = [
    4, 20, 10, 17, 13, 2, 18,
    12, 21, 9, 24, 6, 1, 23,
    7, 22, 8, 19, 11, 3, 16,
    14, 15, 5
]

if len(distances) != 24 or sorted(distances) != list(range(1, 25)):
    st.error("The calendar must contain each distance from 1 to 24 exactly once.")
    st.stop()

# Current date in Ireland
today = dt.datetime.now(ZoneInfo("Europe/Dublin")).date()
#today = dt.date(2026, 12, 10) #testing!!!!!!!!!!!!!!!!!!!!

first = dt.date(YEAR, 12, 1)
last = dt.date(YEAR, 12, 24)

# Number of doors currently unlocked
unlocked = max(0, min(24, (today - first).days + 1))

# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown("""
<style>
.block-container {
    max-width: 760px;
    padding-top: 2rem;
}

h1 {
    text-align: center;
}

.stButton button {
    min-height: 65px;
    width: 100%;
    font-size: 1.15rem;
    font-weight: 700;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🎄 Running Advent Calendar 🎄")

st.markdown("#### 24 days · 24 distances · 300 km")

st.write(
    "Open a door each day to reveal your distance. "
    "Walk or split the runs in two if necessary. "
)

if unlocked == 0:
    st.info("The first door unlocks on 1 December 2026 (Irish time).")

elif today > last:
    st.success("All 24 doors are now unlocked!")

else:
    st.success(f"Day {unlocked} is unlocked!")

# --------------------------------------------------
# ADVENT CALENDAR
# --------------------------------------------------

st.subheader("Your calendar")

for start in range(0, 24, 4):
    cols = st.columns(4)

    for offset, col in enumerate(cols):
        day = start + offset + 1

        with col:
            if day <= unlocked:
                if st.button(
                    f"Day {day} 🎁",
                    key=f"door_{day}",
                    use_container_width=True
                ):
                    st.session_state["selected_day"] = day

            else:
                st.button(
                    f"Day {day} 🔒",
                    key=f"locked_{day}",
                    disabled=True,
                    use_container_width=True
                )

# --------------------------------------------------
# SELECTED DAY REVEAL
# --------------------------------------------------

selected = st.session_state.get("selected_day")

if selected is not None and 1 <= selected <= unlocked:
    st.markdown("---")

    st.metric(
        f"Day {selected} distance",
        f"{distances[selected - 1]} km"
    )


# --------------------------------------------------
# OPTIONAL EARLY REVEAL
# --------------------------------------------------

# Allow tomorrow's distance to be revealed from
# November 30 through December 23.
if first - dt.timedelta(days=1) <= today < last:

    tomorrow_date = today + dt.timedelta(days=1)
    tomorrow_day = (tomorrow_date - first).days + 1

    st.markdown("---")
    st.subheader("Plan tomorrow's run")

    st.write(
        "Need to organise your day? You can reveal "
        "tomorrow's distance early!"
    )

    # Keep the reveal tied to the correct day.
    revealed = (
        st.session_state.get("early_reveal_day")
        == tomorrow_day
    )

    button_label = (
        "Hide tomorrow's distance..."
        if revealed
        else "Reveal tomorrow's distance..."
    )

    if st.button(
        button_label,
        key="early_reveal",
        use_container_width=True
    ):
        if revealed:
            st.session_state["early_reveal_day"] = None
        else:
            st.session_state["early_reveal_day"] = tomorrow_day

        st.rerun()

    if st.session_state.get("early_reveal_day") == tomorrow_day:

        st.metric(
            f"🎁 Tomorrow — Day {tomorrow_day}",
            f"{distances[tomorrow_day - 1]} km"
        )

        st.caption(
            "Tomorrow's calendar door will still "
            "unlock automatically at midnight Irish time."
        )

# --------------------------------------------------
# CHALLENGE PROGRESS
# --------------------------------------------------

st.markdown("---")
st.subheader("Challenge progress")

revealed_km = sum(distances[:unlocked])

st.metric(
    "Kilometres revealed",
    f"{revealed_km} / 300 km"
)

st.progress(revealed_km / 300)

st.caption(
    f"{unlocked} of 24 doors unlocked. "
    "This tracks revealed distances, not completed workouts."
)

