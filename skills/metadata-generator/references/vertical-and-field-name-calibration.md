# Vertical and Field-Name Calibration Reference

Reference data for `metadata-generator`. Loaded on demand when the skill needs to calibrate to a vertical or infer field types from naming patterns.

## Vertical flavor calibration (reference, not template)

Use these as calibration for *terminology*, never as hardcoded templates. Always regenerate based on the specific brief — these are starting points for the SE's vertical, not the answer.

- **Banking:** Households, Accounts (Checking/Savings/Credit), Loan Applications, Transactions, Branches.
- **Wealth:** Households, Financial Goals, Portfolios, Holdings, Advisor assignments.
- **Health Provider:** Patients (Contact), Encounters, Care Plans, Providers, Facilities.
- **Health Payer:** Members (Contact), Plans, Claims, Authorizations, Providers.
- **Retail:** Stores, Products, Orders, Returns, Loyalty Members.
- **Manufacturing:** Assets, Work Orders, Parts, Defects, Suppliers.
- **Telco:** Subscribers, Services, Plans, Devices, Trouble Tickets.
- **Insurance:** Policies, Claims, Coverages, Insured Parties, Adjusters.
- **Public Sector:** Constituents, Cases, Programs, Benefits, Applications.
- **Nonprofit:** Constituents, Campaigns, Gifts, Grants, Programs.

## Field-name-driven heuristics

Match inferred field concepts to these patterns before picking a type. These cover the common cases — for anything ambiguous, fall back to the brief context.

### Type inference from field name

- `*_Amount`, `*_Value`, `*_Balance`, `*_Revenue`, `*_Cost` → Currency.
- `*_Date`, `*_Start`, `*_End`, `*_Due` → Date (or DateTime if time-of-day matters).
- `*_Count`, `*_Qty`, `*_Number` (as integer) → Number(18,0).
- `*_Rate`, `*_Percent`, `*_Utilization` → Percent.
- `Is_*`, `Has_*`, `*_Active`, `*_Enabled` → Checkbox.
- `*_Status`, `*_Stage`, `*_Tier`, `*_Priority`, `*_Severity`, `*_Type`, `*_Category` → Picklist.
- `*_Email` → Email. `*_Phone` → Phone. `*_Url`, `*_Website` → Url.
- `*_Notes`, `*_Description`, `*_Comments` → Long Text Area (32,768).
- `*_Owner`, `*_Assigned_To`, `*_Advisor`, `*_Rep` → Lookup(User).
- `*_Account`, `*_Customer` → Lookup(Account).
- `*_Contact`, `*_Member`, `*_Patient` (when Person Accounts off) → Lookup(Contact).

### Aggregation triggers (Roll-Up Summary candidates)

Only emit a Roll-Up Summary if the parent has child MD records with the implied field:

- `Total_*`, `*_Total`, `Sum_Of_*` → Roll-Up Summary (sum) — otherwise plain Currency/Number.
- `Count_Of_*`, `Number_Of_*`, `*_Count` (when the brief implies counting children) → Roll-Up Summary (count) — otherwise plain Number(18,0).
- `Earliest_*`, `First_*`, `Next_*` → Roll-Up Summary (min) on Date/DateTime field of MD child.
- `Latest_*`, `Most_Recent_*`, `Highest_*`, `Max_*` → Roll-Up Summary (max) on field of MD child.

### Derivation triggers (Formula candidates)

Only emit when the brief explicitly implies a derived value:

- `Days_To_*`, `Days_Since_*`, `Age_In_*` → Formula (Date math, result type Number).
- `Full_Name`, `Display_Name`, `*_Concat` → Formula (Text concat).
- `Is_High_*`, `Is_Past_*`, `Is_Overdue` → Formula (Checkbox from threshold).
