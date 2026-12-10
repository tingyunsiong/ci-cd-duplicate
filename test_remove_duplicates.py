import pandas as pd
from remove_duplicates import remove_duplicates

def test_remove_duplicates():
    df = pd.DataFrame({
        "Student_ID": [1001, 1002, 1002, 1003],
        "Attendance": [85, 90, 90, 75]
    })

    result = remove_duplicates(df)

    assert len(result) == 3
    assert result.duplicated().sum() == 0

def test_no_duplicates():
    df = pd.DataFrame({
        "Student_ID": [1001, 1002, 1003],
        "Attendance": [85, 90, 75]
    })

    result = remove_duplicates(df)

    pd.testing.assert_frame_equal(result, df)
