#!/bin/bash

# Script to create commits throughout 2020
# This will create commits with dates spread across the year

# Configuration
YEAR=2020
START_DATE="${YEAR}-01-01"
END_DATE="${YEAR}-12-31"
FILE_NAME="activity.txt"

# Initialize git repo if not already initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
fi

# Create a file to commit changes to
if [ ! -f "$FILE_NAME" ]; then
    echo "Creating $FILE_NAME..."
    echo "Activity log for $YEAR" > "$FILE_NAME"
fi

# Function to generate random time
random_time() {
    printf "%02d:%02d:%02d" $((RANDOM % 24)) $((RANDOM % 60)) $((RANDOM % 60))
}

# Function to create a commit with a specific date
create_commit() {
    local date=$1
    local time=$2
    local datetime="${date} ${time}"

    # Add some content to the file
    echo "[${datetime}] Activity recorded" >> "$FILE_NAME"

    # Stage the file
    git add "$FILE_NAME"

    # Create commit with the specified date
    GIT_AUTHOR_DATE="${datetime}" GIT_COMMITTER_DATE="${datetime}" \
        git commit -m "Activity on ${date}" --quiet
}

echo "Starting to create commits for $YEAR..."
echo "This may take a few minutes..."

# Counter for commits
commit_count=0

# Loop through each day of 2020
current_date=$START_DATE
while [ "$current_date" != "2021-01-01" ]; do
    # Random number of commits per day (0-3 commits per day for variety)
    num_commits=$((RANDOM % 4))

    for ((i=0; i<num_commits; i++)); do
        time=$(random_time)
        create_commit "$current_date" "$time"
        ((commit_count++))
    done

    # Move to next day
    current_date=$(date -j -v+1d -f "%Y-%m-%d" "$current_date" "+%Y-%m-%d" 2>/dev/null || \
                   date -d "$current_date + 1 day" "+%Y-%m-%d" 2>/dev/null)
done

echo ""
echo "✓ Successfully created $commit_count commits for $YEAR"
echo ""
echo "Next steps:"
echo "1. Review the commits: git log --oneline --date=short"
echo "2. Create a GitHub repository if you haven't already"
echo "3. Add remote: git remote add origin <your-repo-url>"
echo "4. Push to GitHub: git push -u origin main (or master)"
