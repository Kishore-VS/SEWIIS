# Canonical Educational Data Dictionary

| Variable Name | Entity | Type | Range / Domain | Description | Prediction Availability Rule |
|---|---|---|---|---|---|
| `student_id` | Student | String | Unique UUID/Text | Anonymous student identifier | Available at admission |
| `school_id` | Student/School | String | Unique ID | Identifier of enrolled high school | Available at enrollment |
| `school_year` | Timeline | Integer | 1990–2030 | Academic calendar year | Incurred annually |
| `term` | Timeline | Integer | 1, 2, 3, 4 | Academic semester or quarter | Incurred per term |
| `grade_numeric` | Academic | Float | 0.0 – 100.0 | Normalized student GPA / course average | Recorded at term close |
| `attendance_rate` | Attendance | Float | 0.0 – 1.0 | Fraction of enrolled days attended | Recorded daily/term |
| `absent_days` | Attendance | Integer | \(\ge 0\) | Total unexcused and excused absent days | Recorded per term |
| `failed_courses` | Academic | Integer | \(\ge 0\) | Number of courses failed in term | Recorded at term close |
| `cumulative_repeats` | Academic | Integer | \(\ge 0\) | Total prior grade retention instances | Historical record |
| `is_repeated` | Academic | Binary | 0 or 1 | Flag indicating retention in current year | Recorded at term close |
| `infractions_count` | Behavior | Integer | \(\ge 0\) | Total behavioral infraction reports | Logged as event occurs |
| `suspensions_count` | Disciplinary | Integer | \(\ge 0\) | Disciplinary out-of-school suspensions | Logged as event occurs |
| `mobility_count` | Mobility | Integer | \(\ge 0\) | Cumulative school transfer count | Recorded at enrollment |
| `gender` | Demographic | Categorical | FEMALE, MALE, UNKNOWN | Student gender | Available at admission |
| `socioeconomic_status` | Demographic | Categorical | LOW, MIDDLE, HIGH | Household socioeconomic tier | Available at admission |
| `resource_index` | School | Float | 0.0 – 1.0 | Institutional resource rating of school | Published annually |
| `is_dropout` | Outcome | Binary | 0 or 1 | Dropout status evaluated at \(T+1\) | **Strict Future Target Only** |
