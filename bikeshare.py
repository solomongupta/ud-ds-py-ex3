import time
import pandas as pd

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city  - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day   - name of the day of week to filter by, or "all" to apply no day filter
    """
    print("Hello! Let's explore some US bikeshare data!")

    # get user input for city (chicago, new york city, washington)
    cities = list(CITY_DATA.keys())
    while True:
        city = input(
            "Would you like to see data for Chicago, New York City, or Washington? "
        ).strip().lower()
        if city in cities:
            break
        else:
            print("Invalid city. Please choose from Chicago, New York City, or Washington.")

    # get user input for month (all, january, february, ... , june)
    months = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
    while True:
        month = input(
            "Which month? January, February, March, April, May, June, or 'all'? "
        ).strip().lower()
        if month in months:
            break
        else:
            print("Invalid month. Please enter one of: January, February, March, April, May, June, or 'all'.")

    # get user input for day of week (all, monday, tuesday, ... sunday)
    days = ['monday', 'tuesday', 'wednesday', 'thursday',
            'friday', 'saturday', 'sunday', 'all']
    while True:
        day = input(
            "Which day? Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday, or 'all'? "
        ).strip().lower()
        if day in days:
            break
        else:
            print("Invalid day. Please enter a valid day name or 'all'.")

    print('-' * 40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city  - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day   - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    df = pd.read_csv(CITY_DATA[city])

    # convert Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # extract month, day_of_week, and hour from Start Time
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    # filter by month if applicable
    if month != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month_index = months.index(month) + 1
        df = df[df['month'] == month_index]

    # filter by day of week if applicable
    if day != 'all':
        df = df[df['day_of_week'].str.lower() == day.lower()]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""
    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # most common month
    common_month = df['month'].mode()[0]
    print(f"Most common month (1 = January, 6 = June): {common_month}")

    # most common day of week
    common_day = df['day_of_week'].mode()[0]
    print(f"Most common day of week: {common_day}")

    # most common start hour
    common_hour = df['hour'].mode()[0]
    print(f"Most common start hour: {common_hour}:00")

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""
    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # most commonly used start station
    common_start = df['Start Station'].mode()[0]
    print(f"Most commonly used start station: {common_start}")

    # most commonly used end station
    common_end = df['End Station'].mode()[0]
    print(f"Most commonly used end station: {common_end}")

    # most frequent combination of start station and end station trip
    combo_series = df['Start Station'] + " -> " + df['End Station']
    common_trip = combo_series.mode()[0]
    print(f"Most frequent trip: {common_trip}")

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""
    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # total travel time
    total_travel_time = df['Trip Duration'].sum()
    print(f"Total travel time (seconds): {total_travel_time}")

    # mean travel time
    mean_travel_time = df['Trip Duration'].mean()
    print(f"Mean travel time (seconds): {mean_travel_time:.2f}")

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def user_stats(df):
    """Displays statistics on bikeshare users."""
    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # counts of user types
    if 'User Type' in df.columns:
        user_counts = df['User Type'].value_counts()
        print("Counts of user types:")
        print(user_counts.to_string())
    else:
        print("User Type data not available for this city.")

    # counts of gender (only for Chicago and New York City)
    if 'Gender' in df.columns:
        gender_counts = df['Gender'].value_counts(dropna=False)
        print("\nCounts of gender:")
        print(gender_counts.to_string())
    else:
        print("\nGender data not available for this city.")

    # earliest, most recent, most common year of birth (only for Chicago and New York City)
    if 'Birth Year' in df.columns:
        earliest = int(df['Birth Year'].min())
        recent = int(df['Birth Year'].max())
        common = int(df['Birth Year'].mode()[0])
        print("\nBirth year statistics:")
        print(f"Earliest year of birth: {earliest}")
        print(f"Most recent year of birth: {recent}")
        print(f"Most common year of birth: {common}")
    else:
        print("\nBirth Year data not available for this city.")

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def display_raw_data(df):
    """
    Displays raw data in increments of 5 rows upon user request.
    """
    index = 0
    n_rows = df.shape[0]

    while True:
        show = input("Would you like to see 5 lines of raw data? Enter yes or no: ").strip().lower()
        if show != 'yes':
            break

        end_index = min(index + 5, n_rows)
        print(df.iloc[index:end_index])
        index = end_index

        if index >= n_rows:
            print("No more raw data to display.")
            break


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        display_raw_data(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n').strip().lower()
        if restart != 'yes':
            break


if __name__ == "__main__":
    main()
