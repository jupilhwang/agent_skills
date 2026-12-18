# Industry-Specific Demo Patterns

Field-tested patterns for common industries with product recommendations, priorities, narratives, and anti-patterns.

---

## Choosing the Right Foundational Org

Before diving into industry-specific patterns, choose the right demo org foundation:

### Simple Demo Org (SDO)
**Use when**:
- **Industry not specific** - Generic demos not tied to a vertical
- **Latest products/features** - Need recently GA products that may not be in Industry Demo Orgs yet
- **Rapid prototyping** - Want to explore new Salesforce capabilities quickly
- **Cross-industry demos** - Showing platform capabilities across multiple verticals
- **Emerging features** - Demoing bleeding-edge features (Agentforce, Data Cloud, new AI capabilities)

**Sign up**: [STORM (Open in Slack)](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z) or [Unified Demos](https://www.solutionswork.space/demos)

**Why SDO**:
- ✅ Fastest access to newly released products
- ✅ Clean slate for custom demos
- ✅ No industry-specific constraints
- ✅ Updated with each release cycle
- ✅ Great for testing new features before industry adoption

### Industry Demo Orgs (IDOs)
**Use when**:
- **Industry-specific demo** - Healthcare, Financial Services, Manufacturing, etc.
- **Pre-built data models** - Industry objects and relationships already configured
- **Industry best practices** - Org structured following vertical patterns
- **Faster builds** - Industry-specific starter content and demo guides available

**Sign up**: [STORM (Open in Slack)](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z) or [Unified Demos](https://www.solutionswork.space/demos)

**Available IDOs**:

- **Healthcare IDO** / **LSDO (Life Sciences Demo Org)** - See [Healthcare section](#healthcare) for details
- **FINS IDOs** (Financial Services) - Multiple options available, search "FINS" in STORM to see list
- **Manufacturing IDO** - See [Manufacturing section](#manufacturing) for details
- **RCG IDO** (Retail and Consumer Goods) - See [Retail section](#retail) for details
- **Automotive IDO** - Available in STORM
- **Energy on Core IDO** - Available in STORM
- **Public Sector IDO** - Available in STORM
- **EDU IDO** (Education) - See [Education section](#education) for details
- **Nonprofit IDO** - Available in STORM

### Decision Framework

| Scenario | Recommended Org | Why |
|----------|----------------|-----|
| "Show me Agentforce capabilities" | SDO | Latest AI features, cross-industry applicability |
| "Healthcare patient coordination demo" | Healthcare IDO | Pre-built patient objects, care plans, industry data model |
| "Generic Salesforce platform overview" | SDO | No industry constraints, clean slate |
| "Manufacturing with IoT monitoring" | Manufacturing IDO | Equipment objects, Field Service integration pre-configured |
| "Testing new Data Cloud features" | SDO | Fastest access to latest Data Cloud capabilities |
| "Financial advisor productivity" | Financial Services IDO | Client relationships, household hierarchy pre-built |

**Pro Tip**: Start with IDO if available for your industry, fall back to SDO if:
- Industry not covered by IDO
- Need features too new for IDO
- Want full control over data model

---

## Healthcare

### Industry Context
- Highly regulated (HIPAA, compliance)
- Patient outcomes are paramount
- Complex care coordination across teams
- EHR integration challenges
- Value-based care models

### Recommended Products
**Primary**:
- **Health Cloud** - Patient 360, care coordination, care plans
- **Experience Cloud** - Patient portals, appointment scheduling
- **Data Cloud** - Unified patient data from multiple sources

**Secondary**:
- **Service Cloud** - Patient support, case management
- **Marketing Cloud** - Patient engagement, appointment reminders
- **Einstein** - Predictive models, risk scoring

**Foundational Org**:
- **HLS IDO (Healthcare & Life Sciences Industry Demo Org)** - Use as foundation for healthcare demos. Pre-configured with Health Cloud objects, patient data model, and care coordination best practices. Accelerates healthcare demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z))
- **LSDO (Life Sciences Demo Org)** - **New**: Specialized version focused specifically on Life Sciences use cases (pharma, biotech, medical device manufacturers). Includes Life Sciences Cloud features, regulatory compliance, and field force automation.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z))
  - **More info**: [Life Sciences Demo Org Slack Canvas](https://salesforce.enterprise.slack.com/docs/T9099EMFY/F0A2RC9NDAL)

**Choosing Between HLS IDO vs LSDO**:
- **HLS IDO**: Healthcare providers, payers, care coordination, patient engagement
- **LSDO**: Life Sciences companies, pharma sales, medical affairs, regulatory compliance, clinical trials

### What to Emphasize
✅ **Compliance & Security**: HIPAA, audit trails, data encryption
✅ **Patient 360**: Unified view of patient across all touchpoints
✅ **Care Coordination**: Team collaboration, task assignment, care plans
✅ **Outcomes**: Better care quality, patient satisfaction, readmission reduction
✅ **Mobile**: Providers need mobile access at point of care
✅ **Interoperability**: HL7/FHIR standards, EHR integration (conceptual)

### Common Pain Points
- "Providers juggle 5+ systems to see complete patient view"
- "Care team doesn't know what other providers have done"
- "Patients fall through the cracks during transitions of care"
- "Can't identify high-risk patients proactively"
- "Administrative burden reduces time with patients"

### Narrative Structures

**"Care Coordinator's Day"**:
1. Morning review: Dashboard shows patients needing attention
2. Patient alert: High-risk patient needs intervention
3. Complete view: All patient data in one place (meds, history, insurance)
4. Coordinate: Assign tasks to care team, schedule follow-up
5. Mobile: Provider receives task on phone, updates at point of care
6. Outcome: Patient gets coordinated care, avoids readmission

**"Patient Journey"**:
1. Patient schedules appointment via portal
2. Pre-visit: Forms completed online, insurance verified
3. Visit: Provider has complete context, updates care plan
4. Post-visit: Care plan shared with patient and care team
5. Follow-up: Automated reminders, telehealth check-in
6. Outcome: Patient stays engaged, adheres to care plan

### What to Avoid
❌ **Showing PHI/PII**: Use obviously fake data ("John Demo", "555-0100")
❌ **Complex EHR integration**: Keep it conceptual, don't show live HL7 messages
❌ **Compliance details**: Acknowledge HIPAA but don't get into technical controls
❌ **Medical terminology**: Unless audience is clinical, keep language accessible
❌ **Real patient scenarios**: Always use fictional patients

### Demo Data Recommendations
- Patient names: Clearly demo ("John Healthcare Demo", "Sarah Patient Test")
- Conditions: Common, non-sensitive (diabetes, hypertension, routine check-ups)
- Dates: Recent but not today (reduces pressure)
- Providers: Various roles (physician, nurse, care coordinator, specialist)

---

## Financial Services

### Industry Context
- Heavily regulated (SEC, FINRA, compliance)
- Client relationships are everything
- Advisor productivity critical
- Complex products (wealth, banking, insurance)
- Trust and security paramount

### Recommended Products
**Primary**:
- **Financial Services Cloud** - Client 360, relationship management, financial accounts
- **Einstein** - Next Best Action, predictive insights, opportunity scoring
- **Data Cloud** - Unified client data across channels

**Secondary**:
- **Experience Cloud** - Client portals, self-service
- **Service Cloud** - Client support, servicing requests
- **Marketing Cloud** - Client engagement, personalized communications
- **MuleSoft** - Core banking integration (if relevant)

**Foundational Org**:
- **FINS IDOs (Financial Services Industry Demo Orgs)** - Multiple specialized FINS IDOs available for different financial services use cases (wealth management, banking, insurance). Pre-configured with Financial Services Cloud objects, client relationship data models, and industry best practices. Accelerates financial services demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z)) - Search "FINS" to see complete list of available FINS IDOs
  - **Note**: Choose the FINS IDO that matches your specific use case (wealth, banking, insurance)

### What to Emphasize
✅ **Client 360**: Complete view of client relationships, accounts, household
✅ **Advisor Productivity**: Tools to focus on high-value activities
✅ **Compliance**: Audit trails, suitability checks, regulatory reporting
✅ **Personalization**: Next Best Action, tailored recommendations
✅ **Relationship Management**: Household tracking, life events, referrals
✅ **Mobile**: Advisors need access on the go, client meetings

### Common Pain Points
- "Advisors spend more time on admin than with clients"
- "Can't see complete client picture across products"
- "Miss opportunities because we don't know life events"
- "Compliance overhead reduces productivity"
- "New advisors take months to ramp up"
- "Client data siloed across wealth, banking, insurance"

### Narrative Structures

**"Advisor's Morning"**:
1. Dashboard: Alerts on clients needing attention (birthdays, renewals, opportunities)
2. Client meeting prep: Complete relationship view, recent activities, products held
3. Einstein insight: Recommends retirement planning conversation (life event detected)
4. Meeting: Advisor has context, proposes relevant products
5. Follow-up: Service request tracked, compliance documented
6. Outcome: Client satisfied, new opportunity identified, compliant process

**"Client Lifecycle"**:
1. Onboarding: New client, KYC/AML checks, household setup
2. Planning: Financial planning tools, goal tracking
3. Engagement: Regular reviews, proactive recommendations
4. Life event: Marriage/birth detected, triggers reviews
5. Portfolio management: Rebalancing, performance tracking
6. Service: Quick issue resolution, self-service portal

### What to Avoid
❌ **Real financial data**: No actual account numbers, balances, portfolios
❌ **Compliance detail**: Acknowledge regulations but don't show forms
❌ **Complex product structures**: Keep investment products simple
❌ **Actual client names**: Use clearly demo names
❌ **Banking backend**: Don't show core banking systems integration

### Demo Data Recommendations
- Client names: Professional but demo ("Michael Wealth Client", "Thompson Family")
- Account balances: Round numbers, realistic but not extreme
- Products: Standard (checking, savings, retirement accounts, investments)
- Life events: Common (marriage, birth, retirement, home purchase)
- Advisors: Different roles (financial advisor, relationship manager, service rep)

---

## Retail

### Industry Context
- Customer experience is competitive differentiator
- Omnichannel is table stakes
- Personalization drives conversion
- Inventory and fulfillment complexity
- Rapid seasonal changes

### Recommended Products
**Primary**:
- **Commerce Cloud** - B2C/B2B commerce, digital storefront
- **Service Cloud** - Customer support, order management
- **Marketing Cloud** - Personalization, journey orchestration, email campaigns
- **Data Cloud** - Unified customer profile across channels

**Secondary**:
- **Experience Cloud** - Loyalty programs, customer portals
- **Einstein** - Recommendations, demand forecasting, intelligent search
- **Order Management** - Fulfillment optimization, inventory visibility

**Foundational Org**:
- **RCG IDO (Retail and Consumer Goods Industry Demo Org)** - Use as foundation for retail and consumer goods demos. Pre-configured with Commerce Cloud, Service Cloud, and retail-specific data models. Accelerates retail demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z))

### What to Emphasize
✅ **Unified Customer 360**: Same view in store, online, mobile, call center
✅ **Omnichannel**: Buy online pickup in store (BOPIS), return anywhere
✅ **Personalization**: Tailored recommendations, targeted offers
✅ **Service Excellence**: Quick resolution, proactive support, order tracking
✅ **Loyalty**: Rewards programs, VIP treatment, engagement
✅ **Mobile**: Mobile commerce, in-store associate tools

### Common Pain Points
- "Customer buys online, we can't help them in store"
- "No unified view of customer across channels"
- "Generic marketing, not personalized"
- "Inventory visibility issues cause missed sales"
- "Can't identify and retain VIP customers"
- "Service agents don't know customer purchase history"

### Narrative Structures

**"Customer Journey: Buy Online, Return In Store"**:
1. Browse: Customer shops online, sees personalized recommendations
2. Purchase: Buys product, opts for home delivery
3. Issue: Product doesn't fit, needs to return
4. Visit store: Associate sees order history, processes return immediately
5. Upsell: Associate recommends alternative (based on purchase history)
6. Outcome: Customer happy, makes new purchase, loyalty strengthened

**"Day of a Store Associate"**:
1. Morning: Dashboard shows VIP customers expected today
2. Customer arrives: Associate greets by name, knows preferences
3. Product question: Associate checks inventory across all stores
4. Purchase: Applies loyalty points, personalizes receipt
5. Post-sale: Triggered email with related product recommendations
6. Outcome: Customer feels valued, likely to return

**"Seasonal Campaign"**:
1. Planning: Segment customers by behavior, preferences
2. Campaign: Personalized emails with relevant products
3. Engagement: Customer clicks, shops, cart abandonment detected
4. Recovery: Automated cart recovery message with incentive
5. Purchase: Customer buys, loyalty points applied
6. Outcome: Higher conversion, increased basket size

### What to Avoid
❌ **Complex pricing logic**: Keep pricing simple and visible
❌ **Backend inventory systems**: Show inventory visibility, not ERP details
❌ **POS system details**: Focus on customer experience, not transaction processing
❌ **Multiple failed searches**: Always have demo data that returns results
❌ **Empty carts**: Pre-populate cart scenarios

### Demo Data Recommendations
- Customer names: Relatable ("Jessica Shopper", "Mark Retail Customer")
- Products: Recognizable categories (clothing, electronics, home goods)
- Orders: Recent history with variety (online, in-store, returns)
- Loyalty tier: Mix of regular and VIP customers
- Inventory: Always show availability for demo products

---

## Manufacturing

### Industry Context
- Uptime is everything (every minute counts)
- Complex supply chains
- Service and maintenance critical
- Forecast accuracy drives planning
- Regulatory compliance (safety, quality)

### Recommended Products
**Primary**:
- **Manufacturing Cloud** - Operations planning, forecasting, production tracking
- **Field Service** - Service scheduling, mobile workforce, asset maintenance
- **Einstein Analytics** - Dashboards, KPIs, predictive maintenance

**Secondary**:
- **Service Cloud** - Case management, warranty claims
- **Experience Cloud** - Partner/distributor portals
- **Data Cloud** - Supply chain data integration
- **MuleSoft** - ERP integration (conceptual)

**Foundational Org**:
- **Manufacturing IDO (Industry Demo Org)** - Use as foundation for manufacturing demos. Pre-configured with Manufacturing Cloud objects, data model, and industry best practices. Accelerates demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z)) or [Unified Demos](https://www.solutionswork.space/content/resource/kA08c000001IovdCAC/manufacturing-ido-mfg#information)
  - **Pre-built demo guides**: [Industry Demos (IDOs) Resource Library](https://www.solutionswork.space/content/topic/kA0Ka000001ZFxiKAG/industry-demos-idos?recordType=resource&filter=a188c00000EEIlzAAH)

### What to Emphasize
✅ **Visibility**: Real-time view of operations, supply chain, service
✅ **Uptime**: Predictive maintenance, proactive service
✅ **IoT Monitoring**: Real-time equipment diagnostics, battery levels, operational hours, alert status
✅ **Supply Chain**: Demand-supply matching, component tracking, supplier management
✅ **Service Excellence**: Fast response, parts availability, mobile technicians
✅ **Planning**: Accurate forecasts, production scheduling, capacity management
✅ **Mobile**: Field technicians, plant managers need mobile access

### Common Pain Points
- "Can't see across plants, distribution, service operations"
- "Reactive maintenance causes downtime"
- "No visibility into deployed equipment health until it fails"
- "Supply chain disruptions surprise us"
- "Disconnected systems, manual processes"
- "Service technicians don't have right parts"
- "Forecasting errors cascade through supply chain"

### Narrative Structures

**"Plant Manager's Dashboard"**:
1. Morning review: Dashboard shows all plants, alerts on issues
2. Alert: Component shortage threatens production schedule
3. Investigate: Drill into supplier performance, see delay
4. Action: Adjust production schedule, alert affected customers
5. Predictive insight: Einstein flags potential equipment failure
6. Service dispatch: Technician dispatched proactively
7. Outcome: Avoided downtime, customer impact minimized

**"Predictive Maintenance Journey"**:
1. Equipment: Machine monitored via IoT sensors
2. Alert: Einstein predicts failure in 2 weeks
3. Service created: Work order generated automatically
4. Schedule: Technician scheduled during planned downtime
5. Repair: Technician has parts, completes repair
6. Outcome: No unplanned downtime, lower repair costs

**"Supply Chain Visibility"**:
1. Demand signal: Large order comes in
2. Check capacity: System shows capacity across plants
3. Supply check: Component availability across suppliers
4. Allocation: Production scheduled, suppliers notified
5. Tracking: Real-time view of component delivery
6. Outcome: On-time delivery, no surprises

### Technical Implementation Guidance

**Understanding Requirements First**:

Before building, assess customer needs:
- **Equipment Tracking**: Do they need to monitor deployed assets in the field? (e.g., generators, machinery, vehicles)
- **IoT Monitoring**: Real-time diagnostics from connected devices? (battery levels, operational hours, sensor data)
- **Parts Inventory**: Service parts tracking and availability across technicians/warehouses?
- **Predictive Maintenance**: AI-driven failure predictions based on equipment telemetry?
- **Mobile Service**: Field technician mobile access for diagnostics and repairs?

**IoT Health Dashboard Example (LWC)**:

When customer needs real-time equipment monitoring, build an **Equipment Health Dashboard**:

**What to Show**:
- **Interactive Map**: Deployed units with geolocation (use Leaflet.js or Salesforce Maps)
- **Live Status Indicators**: Color-coded by health (green = healthy, yellow = warning, red = critical)
- **Key Metrics Per Unit**: Battery level (%), operational hours, alert count
- **Click-Through Detail**: Click any unit to drill into:
  - Diagnostic history (IoT data over time)
  - Recent alerts and warnings
  - Maintenance history
  - Auto-generate service request button

**Technical Components**:
1. **Custom Objects**: Equipment__c (with Location__c, Battery_Level__c, Operational_Hours__c, Status__c)
2. **IoT Integration**: Platform Events or REST API to receive real-time telemetry
3. **LWC Component**: `equipmentHealthDashboard` with Leaflet.js map integration
4. **Apex Backend**: Query equipment records with geolocation, aggregate alert counts
5. **Flow/Apex**: Auto-create Work Order when service request button clicked

**Demo Flow**:
1. Dashboard loads: Map shows 20+ units across region
2. Filter by status: Show only "Critical" units (3 red pins)
3. Click unit: Side panel shows details - battery at 15%, overheating alert
4. View diagnostic history: Chart shows battery degradation over 30 days
5. Click "Create Service Request": Auto-populates Work Order with unit details, location, and recommended parts
6. Outcome: Proactive service dispatch before failure occurs

**Why This Works**:
- **Visual Impact**: Map + real-time data = immediate wow factor
- **Business Value**: Prevents downtime through proactive monitoring
- **Storytelling**: "Your service team can see every unit's health in real-time"
- **Feasible**: Can be built in 1-2 days with Manufacturing IDO foundation

**Key Considerations**:
- Use **mock IoT data** for demo (don't require live sensors)
- Pre-populate equipment with realistic telemetry history
- Keep map simple (don't zoom too far out, keep units clustered)
- Have 1-2 units in "critical" state for dramatic effect
- Ensure mobile-responsive for field technician story

### What to Avoid
❌ **Deep ERP integration**: Keep system integration conceptual
❌ **Complex BOM structures**: Simplify bill of materials
❌ **MRP calculation details**: Don't show material requirements planning logic
❌ **Real supplier names**: Use demo supplier names
❌ **Complex scheduling algorithms**: Show results, not calculation

### Demo Data Recommendations
- Plant names: Clear demo ("Demo Plant North", "West Coast Manufacturing")
- Products: Simple manufactured goods (widgets, assemblies, components)
- Work orders: Mix of planned and emergency
- Equipment: Various types (presses, assembly lines, testing equipment)
- Technicians: Various skills and locations

---

## Public Sector

### Industry Context
- Constituent service is mission
- Transparency and accountability critical
- Budget constraints
- Complex eligibility rules
- Multi-agency coordination

### Recommended Products
**Primary**:
- **Public Sector Solutions** - Case management, program delivery, eligibility
- **Experience Cloud** - Constituent portals, self-service, transparency
- **Service Cloud** - Omnichannel service, case routing

**Secondary**:
- **OmniStudio** - Application workflows, eligibility determination
- **Einstein** - Case routing, workload prediction
- **Marketing Cloud** - Constituent communications, notifications

**Foundational Org**:
- **Public Sector IDO (Public Sector Industry Demo Org)** - Use as foundation for public sector demos. Pre-configured with Public Sector Solutions, case management, and constituent service data models. Accelerates public sector demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z))

### What to Emphasize
✅ **Constituent Experience**: Easy access to services, clear status, self-service
✅ **Case Management**: Efficient handling, collaboration, resolution tracking
✅ **Transparency**: Constituents can see status, understand process
✅ **Efficiency**: Reduce processing time, eliminate duplicate data entry
✅ **Accessibility**: Mobile, multilingual, ADA compliant
✅ **Cross-Agency**: Coordination between departments

### Common Pain Points
- "Constituents have to tell their story multiple times"
- "No visibility into case status"
- "Manual, paper-based processes slow everything down"
- "Can't coordinate across departments"
- "Eligibility determination is complex and slow"
- "Call volume overwhelms staff"

### Narrative Structures

**"Permit Application Journey"**:
1. Apply: Constituent applies online for building permit
2. Submit: Documents uploaded, payment processed
3. Review: Routed to right inspector, collaboration on questions
4. Inspection: Inspector receives mobile assignment, completes on-site
5. Update: Constituent sees status update in real-time
6. Outcome: Faster approval, better constituent experience

**"Benefit Enrollment"**:
1. Screening: Quick eligibility screening online
2. Application: Guided application with conditional logic
3. Documentation: Upload required documents
4. Determination: Automated eligibility check where possible
5. Approval: Caseworker review and approval
6. Outcome: Faster enrollment, accurate eligibility

**"Contact Center Agent"**:
1. Call: Constituent calls about application status
2. Lookup: Agent sees complete history, all interactions
3. Answer: Agent provides status, no need to transfer
4. Update: Agent updates case, adds notes
5. Proactive: System flags other benefits constituent qualifies for
6. Outcome: First-call resolution, proactive service

### What to Avoid
❌ **Political topics**: Keep demos apolitical
❌ **Real constituent data**: Always use fake data
❌ **Complex regulations**: Acknowledge but don't dive into details
❌ **Agency internal politics**: Focus on constituent experience
❌ **Sensitive programs**: Use neutral examples (permits, licenses vs controversial programs)

### Demo Data Recommendations
- Constituent names: Clearly demo ("John Constituent", "Maria Resident")
- Programs: Universal (permits, licenses, applications)
- Cases: Various stages (new, in review, approved, denied)
- Staff: Various roles (caseworker, supervisor, inspector)
- Outcomes: Positive (approvals, successful resolutions)

---

## Nonprofit

### Industry Context
- Mission-driven organizations with limited resources
- Donor and volunteer management critical
- Program delivery and impact measurement
- Grant management and compliance
- Fundraising efficiency paramount
- Need to demonstrate impact to stakeholders

### Recommended Products
**Primary**:
- **Nonprofit Cloud** - Donor management, fundraising, program management, case management (successor to NPSP)
- **Agentforce for Nonprofits** - AI agents for donor engagement, volunteer coordination, case management
- **Experience Cloud** - Donor portals, volunteer hubs, program participant portals

**Secondary**:
- **Marketing Cloud** - Donor communications, campaign management, event marketing
- **Data Cloud** - Unified constituent data across touchpoints
- **Einstein** - Donor scoring, giving predictions, engagement insights

**Specialized AppExchange Solutions**:
- **Animal Shelter Starter Pack** (Salesforce Labs) - For animal welfare/rescue demos: [AppExchange Link](https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000G0zBTUAZ)
- **Sustainable Development Goal (SDG) Starter Pack** (Salesforce Labs) - For SDG tracking: [AppExchange Link](https://appexchange.salesforce.com/appxListingDetail?listingId=874d6137-448e-462e-8e25-bf17a0f3a544)

**Migration Note**:
- Organizations on **NPSP** (Nonprofit Success Pack) should consider upgrading to **Nonprofit Cloud** for modern features and better integration

**Foundational Org**:
- **Nonprofit IDO (Nonprofit Industry Demo Org)** - Use as foundation for nonprofit demos. Pre-configured with Nonprofit Cloud objects, donor management, fundraising, and program delivery data models. Accelerates nonprofit demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z))

### What to Emphasize
✅ **Donor 360**: Complete view of donor relationships, giving history, engagement
✅ **Fundraising Efficiency**: Campaign management, major gift pipelines, recurring donations
✅ **Program Impact**: Track outcomes, measure success, report to funders
✅ **Volunteer Management**: Recruitment, scheduling, engagement, retention
✅ **Grant Management**: Application tracking, reporting, compliance
✅ **Cost Efficiency**: Maximize impact per dollar spent on technology

### Common Pain Points
- "Donor data scattered across multiple systems"
- "Can't track program outcomes and demonstrate impact"
- "Manual processes waste staff time on admin instead of mission"
- "Losing donor engagement after initial gift"
- "Volunteers sign up but don't stay engaged"
- "Grant reporting is time-consuming and error-prone"
- "Can't segment donors for targeted campaigns"

### Narrative Structures

**"Development Officer's Day"**:
1. Morning dashboard: Major donor renewal due, engagement declining
2. Review history: Complete giving history, event attendance, volunteer activity
3. Einstein insight: Recommends personalized outreach based on interests
4. Personal touch: Development officer reaches out with specific program update
5. Engagement: Donor responds positively, schedules visit
6. Outcome: Renewal secured, donor upgrades gift amount

**"Program Participant Journey" (Social Services)**:
1. Intake: Individual applies for services via online portal
2. Assessment: Case manager reviews needs, determines eligibility
3. Program enrollment: Matched to appropriate programs
4. Service delivery: Track progress, outcomes, milestones
5. Collaboration: Case manager coordinates with community partners
6. Impact: Participant achieves goals, outcomes tracked for reporting

**"Fundraising Campaign Success"**:
1. Planning: Segment donors by giving history, interests, capacity
2. Campaign launch: Personalized appeals via email, direct mail, social
3. Engagement: Track opens, clicks, donations in real-time
4. Agentforce: AI agent answers donor questions, provides updates
5. Dashboard: Live campaign progress, goal tracking
6. Outcome: Exceed goal, identify major donor prospects

**"Animal Shelter Demo" (using Animal Shelter Starter Pack)**:
1. Intake: Animal arrives at shelter, photos and details captured
2. Care tracking: Veterinary visits, medications, behavior notes
3. Adoption portal: Public browses available animals
4. Matching: Potential adopter submits application, screened
5. Home visit: Mobile app for field staff, approval workflow
6. Outcome: Successful adoption, follow-up tracking

**"SDG Impact Tracking" (using SDG Starter Pack)**:
1. Goal setting: Organization maps programs to UN Sustainable Development Goals
2. Data collection: Program staff track activities and outcomes
3. Measurement: Aggregate impact across programs (e.g., Goal 4: Quality Education)
4. Reporting: Dashboards show progress against SDG targets
5. Storytelling: Impact reports for donors and board
6. Outcome: Demonstrate alignment with global goals, attract SDG-focused funders

### What to Avoid
❌ **Real donor data**: Always use clearly demo names and amounts
❌ **Sensitive program data**: Use neutral program examples, not controversial causes
❌ **Complex grant compliance**: Acknowledge but don't dive into regulatory detail
❌ **Overhead ratio debates**: Keep focus on impact, not administrative costs
❌ **Naming real organizations**: Use fictional nonprofit names

### Demo Data Recommendations
- Organization name: Clearly demo ("Northern Demo Nonprofit", "Community Impact Foundation")
- Donor names: Professional but demo ("Sarah Philanthropist", "Johnson Family Foundation")
- Gift amounts: Realistic range ($25-$100,000+)
- Programs: Universal appeal (education, health, environment, animal welfare)
- Volunteers: Various engagement levels (one-time, regular, leadership)
- Impact metrics: Positive outcomes (people served, goals achieved, communities improved)

---

## Education

### Industry Context
- Student success is paramount
- Complex stakeholder ecosystem (students, parents, faculty, alumni, administration)
- Recruitment and retention challenges
- Lifelong relationship from prospect to alumnus
- Accreditation and compliance requirements
- Need for personalized student experiences

### Recommended Products
**Primary**:
- **Education Cloud** - Student lifecycle management, recruitment, advising, success planning
- **Experience Cloud** - Student portals, parent portals, alumni communities
- **Service Cloud** - Student support services, help desk, advising

**Secondary**:
- **Marketing Cloud** - Recruitment campaigns, student communications, alumni engagement
- **Einstein** - Student success predictions, risk identification, personalized recommendations
- **Data Cloud** - Unified student data across systems (SIS, LMS, finance)

**Foundational Org**:
- **EDU IDO (Education Industry Demo Org)** - Use as foundation for education demos (K-12, College, Higher Education). Pre-configured with Education Cloud objects, student data model, recruitment & admissions, and student success features. Accelerates education demo builds significantly.
  - **Sign up via**: STORM ([Open STORM in Slack](https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z)) - Select **EDU IDO Hybrid 2025** for Education Cloud Winter '26
  - **More info**: [EDU IDO Canvas Documentation](https://salesforce.enterprise.slack.com/docs/T9099EMFY/F05ASKTRADV)
  - **Release Notes**: Available in canvas link above
  - **Known Issues**: Check canvas for post-spin instructions

### What to Emphasize
✅ **Student 360**: Complete view of student journey from prospect to alumnus
✅ **Personalized Support**: Proactive advising, early intervention, success planning
✅ **Recruitment**: Pipeline management, yield optimization, personalized engagement
✅ **Retention**: Risk identification, intervention tracking, success coaching
✅ **Alumni Engagement**: Lifelong relationships, career services, fundraising
✅ **Collaboration**: Connect students, faculty, advisors, support services

### Common Pain Points
- "Students fall through the cracks, we don't know who's struggling"
- "Advisors don't have complete picture of student needs"
- "Manual recruitment processes, can't personalize at scale"
- "Alumni disconnect after graduation"
- "Data silos between admissions, academics, student services, finance"
- "Can't identify at-risk students early enough"
- "Faculty don't have visibility into student support services"

### Narrative Structures

**"Student Success Journey"**:
1. Recruitment: Prospective student engages with personalized content
2. Admission: Application tracked, decision communicated
3. Enrollment: Onboarding checklist, orientation, course registration
4. Academic journey: Grades tracked, Einstein flags risk of failure
5. Intervention: Advisor reaches out, connects to tutoring services
6. Success: Student graduates, transitions to alumni community
7. Outcome: Higher retention, better outcomes, lifelong engagement

**"Academic Advisor's Dashboard"**:
1. Morning review: Dashboard shows students needing attention
2. Risk alert: Einstein identifies student at risk of dropping out
3. Complete view: Grades, attendance, financial holds, engagement metrics
4. Proactive outreach: Advisor schedules check-in meeting
5. Collaboration: Connects student to tutoring, counseling, financial aid
6. Tracking: Monitor progress, adjust success plan
7. Outcome: Student back on track, retention improved

**"Recruitment Pipeline"**:
1. Inquiry: Prospective student requests information
2. Engagement: Personalized communications based on interests (major, sports, location)
3. Application: Application status tracked, reminders sent
4. Decision: Acceptance letter sent, yield campaign begins
5. Deposit: Student commits, onboarding workflow triggered
6. Outcome: Improved yield rate, better student fit

**"Alumni Engagement"**:
1. Graduation: Student becomes alumnus, welcomed to alumni community
2. Career services: Job board access, networking events
3. Engagement: Personalized updates about program, campus news
4. Giving: Targeted fundraising based on giving capacity and affinity
5. Volunteering: Mentorship, recruiting, speaking opportunities
6. Outcome: Engaged alumni, increased giving, strong network

### Demo Naming Convention

**Institution Name**:
- **Ideal**: Use the customer's actual institution name for maximum personalization and relevance
- **Generic fallback**: **Connected University** - Use as default demo name when keeping it generic

This personalization helps prospects envision the solution in their own environment.

### Demo Strategy & Value Statements

Strategic topics with value statements and competitive positioning to strengthen your education demos.

#### Topic: Unify and Personalize Every Interaction (Data Driven Communications)

**Value Statements**:
- Personalized messaging for every student that adapts to their behavior across channels
- Integrated automation driven by data and advisor's flow of work
- **Stat**: 82% of students need more proactive and personalized support from their institution than they did five years ago (Source: Connected Education Report, Fourth Edition)

**Competitive Value**:
- Integrated marketing capabilities are driven by the same platform and data that advisors use in their flow of work
- Marketers can collaborate on automated communication journeys that require no additional effort from advisors
- **Key differentiator**: Platform-native marketing vs point solutions requiring separate integrations

#### Topic: Student Success Homepage (Understand the Student 360)

**Value Statements**:
- Agents can help employees in the flow of their work, to boost efficiency and scale your team
- **Stat**: 76% of EDU Leaders said their AI-related strategy is focused on boosting education experiences and student services (EDUCAUSE AI Landscape Study, 2024)

**Competitive Value**:
- The homepage for the advisor brings all of the relevant information the advisor needs to be successful into one place
- **Key differentiator**: Unified workspace vs multiple logins and systems

#### Topic: Advisor Dashboard (Understand the Student 360)

**Value Statements**:
- Enables admins and advisors to report on anything in Education Cloud that is important for them to know
- Advisors can feel empowered to create their own reports and dashboards to answer questions they have about their caseload
- We are not limiting what they need to know about their caseload

**Competitive Value**:
- With Education Cloud, admins and advisors can create reports and dashboards about their caseload without being limited to what the point solution offers
- This enables the advisor to understand what is important to them
- **Key differentiator**: Flexible reporting vs pre-built reports only

#### Topic: Caseload Segmentation and Campaigns (Understand the Student 360)

**Value Statements**:
- **Stat**: 78% of students say personalized messages help convey that their college/university cares about their success (1st Connected Student Report)
- **Stat**: Empowered administrative and academic teams to lift productivity by 12% (The Total Economic Impact of Salesforce for Education - Forrester 2023)

**Competitive Value**:
- **EAB compete**: Critical to show segmentation and campaigning
- Learner profile allows us to show how this can be done, and with Marketing Cloud, we can automate much of the work for advisors
- Discussing how journeys as communications plans will save advisors time
- **Key differentiator**: Automated journeys vs manual outreach

#### Topic: Student Record (Understand the Student 360)

**Value Statements**:
- **Stat**: Nucleus Research found that the average institution uses 35 different systems to manage the student journey
- Education Cloud integrates with other key institution technology, like the SIS and LMS, to ensure you get a holistic picture of your students
- The student record surfaces everything you need to know about the student in one place, without overwhelming you with too much data
- It covers the entire student lifecycle, ensuring you know how other departments engage with them

**Competitive Value**:
- Education Cloud can be used across the entire student lifecycle, giving you a true 360 degree view of the student
- Most competitors are point solutions focused on a specific vertical
- **Key differentiator**: Lifecycle platform vs vertical point solutions

#### Topic: Data Cloud Profile (Understand the Student 360)

**Value Statements**:
- The Data Cloud Profile makes it possible to unlock trapped data across siloed systems to drive holistic success

**Competitive Value**:
- Our competitors don't offer anything like this
- Data Cloud allows institutions to bring data from disparate systems into one place, creating a true student 360
- **Key differentiator**: Data Cloud integration vs competitors with no data unification capability

#### Topic: Predictive Analytics (Understand the Student 360)

**Value Statements**:
- Customer controls what they want to predict, how they make the prediction, and who has access to see the predictions

**Competitive Value - Compared with EAB**:

| Feature | Salesforce Education Cloud | EAB |
|---------|----------------------------|-----|
| **Data Control** | Customer has complete control of the data they want to use for prediction | EAB manages the process for customers |
| **Prediction Speed** | Faster speed to prediction | Requires years of data from the SIS to create predictions, can take a year for predictions to appear |
| **Prediction Depth** | Make multiple predictions on a record with insights and recommendations | Provides one prediction without details about why a student is at risk |
| **What to Predict** | Customer controls what they want to predict | Limited to EAB's pre-defined predictions |

**Key differentiators**:
- Customer control vs managed service
- Speed to value (immediate vs 1+ year wait)
- Rich insights vs single risk score
- Multiple predictions vs single prediction

#### Topic: Alerts (Understand the Student 360)

**Value Statements**:
- Configurable Alerts
- Actionable
- Reportable
- Automated or manual
- List-views and Mass actions

**Competitive Value**:
- Education Cloud is a deeply unified and configurable platform
- Record Alerts can be triggered from other systems and then used for reporting and actions within the world's No.1 CRM Platform
- **Key differentiator**: Deep platform integration vs siloed alerting systems

#### Topic: Success Team (Understand the Student 360)

**Value Statements**:
- **Stat**: 60% of students are unaware of the full array of services offered to them at their institution, which creates a disconnected student experience (Driving Toward a Degree 2023: Awareness, Belonging, and Coordination, Tyton Partners, 2023)
- Success Teams allow students to quickly access a list of people resources available to them
- Provides staff a list of who to connect students with when a question outside of their scope arises

**Competitive Value**:
- Success Teams bring in resources from across all student success use cases into one place
- Unlike competitors, our platform is not just for advising, but other key areas related to student success, like career services or financial services
- **Key differentiator**: Cross-functional platform vs advising-only point solutions

#### Topic: Interaction Summaries (Understand the Student 360)

**Value Statements**:
- For many institutions, note sharing is challenging, making it difficult for staff members to understand how a student is being supported
- Notes lived in emails, spreadsheets, or were never documented at all
- Interaction summaries make it easy for staff to get a holistic view of the student
- Interaction summaries are incredibly flexible so they can be scaled across many departments

**Competitive Value**:
- Salesforce security ensures notes are visible only to the people who should have access, allowing you to scale functionality across departments
- **Key differentiator**: Granular security controls vs open note sharing or siloed departmental systems

#### Topic: Care Plans/Action Plans/Program Management (Understand the Student 360)

**Value Statements**:
- Structured support planning across departments
- Track progress against goals and milestones
- Coordinate care across multiple support teams

**Competitive Value**:
- Flexible framework that scales across student success departments
- **Key differentiator**: Unified care planning vs department-specific solutions

#### Topic: Advisee Case Record (Understand the Student 360)

**Value Statements**:
- The case framework gives staff the autonomy to support students and do the work they need to do, without getting overwhelmed or bogged down by extraneous information
- The case framework allows institutions to use Education Cloud across student success departments (like financial services, career services, etc.), ensuring the right data is seen by the right people, and data meant for only certain offices stays secure

**Competitive Value**:
- The case framework allows Education Cloud to be more than just an advising solution - it is a solution that can be scaled across all student services, creating true holistic support
- **Key differentiator**: Multi-departmental case management vs single-purpose advising tools

#### Topic: Learner Progress Summary (Understand the Student 360)

**Value Statements**:
- Learner Progress Summary allows you to streamline degree progress, empower learners to make informed program decisions, and shape each unique academic journey with an intuitive interface
- Students and staff are navigating multiple systems and spreadsheets to provide student support. The Learner Progress Summary brings an overview of key academic progress data in one place

**Competitive Value**:
- Intelligent Degree Planning, which includes the Learner Progress Summary, is competitive functionality with our main competitors
- **Important**: It is included in Education Cloud, instead of being an additional cost like many of our competitors
- The Learner Progress Summary specifically is valuable because of the quick snapshot it provides
- **Key differentiator**: Included vs add-on cost for competitors

#### Topic: Student Insights for Advisors (Understand the Student 360)

**Value Statements**:
- Student Insights makes it possible to unlock trapped data across siloed systems to drive holistic success
- **Stat**: 70% of education leaders said their AI-related strategy is focused on boosting educational experience & student services (EDUCAUSE AI Landscape Study, 2024)

**Competitive Value**:
- Our competitors don't offer anything like this!
- **Key differentiator**: AI-powered insights vs basic reporting

#### Topic: Advising Agent (Understand the Student 360)

**Value Statements**:
- Increased advisor efficiency, increased student engagement, better student retention
- **Stat**: 70% of education leaders said their AI-related strategy is focused on boosting educational experience & student services (EDUCAUSE AI Landscape Study, 2024)

**Competitive Value**:
- Our competitors don't offer anything like this!
- **Key differentiator**: Autonomous AI agents vs rules-based automation or no AI capability

#### Topic: Student Goals Agent for Staff (Understand the Student 360)

**Value Statements**:
- AI-powered goal tracking and recommendations for staff
- Proactive suggestions for student support interventions

**Competitive Value**:
- Unique Agentforce capability
- **Key differentiator**: AI-driven goal management vs manual tracking

#### Topic: Pulse Checks (Understand the Student 360)

**Demo Focus**: Assess learner engagement, satisfaction, and overall well-being by using pulse checks. Create recurring or one-time pulse checks from templates and assign them to advisees. Demo segment focuses on Sofia receiving and responding to a pulse check and Adam reviewing Sofia's weekly wellbeing trends.

**Value Statements**:
- Wellbeing is top of mind for senior leaders and students
- **Stat**: 42% of students say digital communications around wellbeing and ways to best manage stress show that an institution is invested in their success (Salesforce First Connected Student Report, 2020)

**Competitive Value**:
- **EAB Navigate**: Offers a survey feature for their student app. Note: EAB's student app is not well reviewed with a 2 out of 5 on the Apple App Store
- **Stellic**: Does not offer a survey or pulse check solution
- **Key differentiator**: Wellbeing-focused pulse checks vs basic surveys or no capability

#### Topic: Intelligent Degree Planner (Understand the Student 360)

**Demo Focus**: The Intelligent Degree Planner allows both students and advisors to plan for the students' progress against their degree by streamlining degree planning, allowing students to make informed degree decisions, and shape each unique academic journey with an intuitive interface. Demo segment focuses on Adam reviewing Sofia's Learner Pathway before their appointment to see an overview of her progress.

**Value Statements**:
- The planner allows you to easily search and select eligible courses from a student's plan to meet requirements, or explore all available courses, keeping students on track to meet their graduation goals, decreasing their time to degree
- The planner serves as a sandbox space where staff and students can collaborate together, ensuring the student stays on track

**Competitive Value**:
- Functionality is included in Education Cloud - for most of our competitors, this is an add-on tool/cost
- **Key differentiator**: Included collaborative degree planning vs add-on cost for competitors

#### Topic: Learner Pathway Templates (Understand the Student 360)

**Demo Focus**: Learner Pathway Templates allow you to streamline the degree planning experience with pre-built pathway templates for students. Offer multiple pathway templates for the same program or create recommended pathways for students to customize in a way that best suits their objectives. Demo segment focuses on a staff member creating a Learner Pathway template, and the necessary objects in the data model to create these templates.

**Note**: This demo is intended for an audience that needs an understanding of the data model for degree planning (ex: registrar staff), not necessarily business users (ex: advisors).

**Value Statements**:
- Learner Pathway Templates provide a foundation for students as they plan for their degree, allowing them to leverage a recommended path that meets key graduation requirements
- Learner Pathway Templates can be scaled across an institution, saving staff valuable time

**Competitive Value**:
- Functionality is included in Education Cloud - for most of our competitors, this is an add-on tool/cost
- If a customer already has Pathway Templates built in another tool, like the SIS, they can be imported into Education Cloud
- **Key differentiator**: Included with import capability vs add-on cost for competitors

#### Topic: Appointments/Scheduling (Understand the Student 360)

**Demo Focus**: Appointment Scheduling provides a central, self-service system for managing appointments across the student lifecycle. Students can schedule directly with staff members or departments for a variety of topics. Staff can also schedule appointments on behalf of students from their records. Demo segment focuses on Sofia scheduling an appointment with her advisor, Adam, in her student portal.

**Value Statements**:
- **Stat**: 60% of students are unaware of the full array of services offered to them at their institution, which creates a disconnected student experience (Driving Toward a Degree 2023: Awareness, Belonging, and Coordination, Tyton Partners, 2023)
- **Customer Success**: UM reduced the number of advising tools from 15 to 1. Salesforce for Education allows for students to book appointments faster and easier, and led to a 141% increase in advising appointments in the first two years (University of Maryland customer success story)

**Competitive Value**:
- Appointment scheduling in Education Cloud is highly flexible, and can be used across campus services - advisors, faculty, and staff can all be in one scheduling tool
- Institutions decide the topics, locations, durations, and channels for appointments, allowing you to optimize both the staff and student experience
- You can also leverage queue management for the drop-in appointment process, serving students more efficiently
- **Key differentiator**: Cross-campus unified scheduling vs multiple department-specific tools (UM: 15 to 1)

#### Topic: Action Center (Understand the Student 360)

**Demo Focus**: The Action Center is for learners to:
- View care plans, action plans, and tasks associated with their record
- View progress and update the status of tasks
- View action plan templates and create their own action plans
- Complete assigned Pulse Checks

**Value Statements**:
- Research from IPEDs and the third edition of the Connected Student Report reveal that institutions have an opportunity to improve the student experience by taking a holistic approach
- **Stat**: While students who feel like they belong are 2x more likely to have a great experience, only 12% report they totally belong
- Results show that students who received tailored support from their institution are more satisfied with their experience (Sources: IPEDS Data; Connected Student Report, 3rd Edition)

**Competitive Value**:
- The Action Center is an essential feature to present personalized, actionable information and tools to empower a student's journey
- **Key differentiator**: Personalized action hub vs generic portals

#### Topic: 24/7 Support with an Agent (Understand the Student 360)

**Demo Focus**: The Education Cloud portal can be configured to showcase the Connected University Agentforce Service Agent. The Connected University Agent enhances the constituent's (Sofia's) Education Cloud experience through intelligent automation and personalized assistance.

**Value Statements**:
- Agentforce gives you agents that are autonomous and proactive—they can work independently and don't require pre-determined prompts to take action
- They can anticipate, plan, and reason with minimal help
- They can automate entire workflows or processes - make decisions - adapt to new information, all without human intervention
- You can tell them when to hand-off seamlessly to a human

**Competitive Value**:
- Trusted and secure
- Scalable and accurate
- Easy to customize
- Customer 360 integrated
- Unified metadata platform
- Open ecosystem
- **Key differentiator**: Autonomous AI agents vs chatbots or no 24/7 support capability

### Post-Spin Setup Instructions

After spinning up the EDU IDO, complete these critical setup steps to ensure demos work properly. Reference the [EDU I-DO Help U Feature Guide](https://salesforce.enterprise.slack.com/docs/T9099EMFY/F05ASKTRADV) for links to post-spin instructions, known issues, and feature guides.

#### Setup for Recruitment & Admissions

**STEP 1 - Request a New Org**:
- Spin up the latest Education Industry Demo Org in Q Central or from STORM
- Select **EDU IDO Hybrid 2025** for Education Cloud Winter '26
- View IDO Release Notes available in the canvas link above
- Check Known Issues and Post-Spin Instructions

**STEP 2 - Salesforce Scheduler Setup**:
1. (If you haven't already done so) Open **Recruitment & Admissions** app → Sofia Sanders Person Account → Drop-down in compact header → **Update Sofia's Data**
2. Open the App Launcher, search for **Service Resources**, and go to the **All Service Resources** list view
3. Find and open **Rachel Whitman**
4. Click **Related**
5. Under Service Territories, open **STM-0047** record for Admissions Office
6. Edit the **End Date** field at bottom of page to **1/1/2028**
7. Return to the Service Resource record for Rachel Whitman
8. In **Shifts** related list item, click **New**:
   - Start Time Date: enter today's date and 8:00 AM
   - End Time Date: enter today's date and 5:00 PM
   - Status: **Confirmed**
   - Service Resource: **Rachel Whitman**
   - Service Territory: **Admissions Office**
   - Type: **Recurring**
   - Recurrence End Date: choose a date in the future
   - Frequency: **Daily**
   - End Date: enter same date as Recurrence End Date
   - Recurrence Start Date: enter today's date
   - Click **Save**
9. In the newly created Shift record, next to **Shift Engagement Channels**, click **New**:
   - Select **All Engagement Channels Supported**
   - Click **Save**
10. Return to the newly created Shift record, next to **Shift Work Topics**, click **New**:
    - Select **All Work Topics Supported**
    - Click **Save**

For more information, check out the [Scheduler Demo Lab](https://salesforce.enterprise.slack.com/docs/T9099EMFY/F05ASKTRADV) and Solutions Central post.

**STEP 3 - Update Data**:
1. Open the **Recruitment & Admissions** app in Salesforce
2. Navigate to **Sofia Sanders' Person Account** record
3. Click **Update Sofia's Data** from the Quick Actions menu
4. Refresh the record page
5. Confirm that only one Record Alert appears
6. Remove the SE Instruction component from the page layout

**STEP 4 - Set Up Sales Engagement**:
1. **Enable Sales Engagement**: Setup → Sales Engagement Settings → Automate → Click the Blue Button: **[Set Up and Enable Sales Engagement]**
2. **Wait 5-10 Minutes**: Run the Cadence Reset Utility Bar Flow and check to make sure the R&A Opportunities have a Cadence Assigned on the Page Layout for Demoing

**STEP 5 - Service Portal / Agent**:
1. Setup → **Agentforce Agents**
2. Open **Connected University Agent** in Builder
3. Click **Activate**
4. In Education Cloud portal Builder (Setup → Sites → Education Cloud):
   - In each of the various Home page variation(s) you need to demo:
     - Add **Embedded Messaging Component**
     - Set **Embedded Web Deployment** to **SDO_Messaging_for_Web**
     - Set **Chat Button Visibility**: Always Visible
   - Click **Publish** and Publish
5. Open Flow: **SDO Service - MIAW Omni-Flow**:
   - In **Route to Queue** element change **Route To**: **Agentforce Service Agent** and set Agent to **Connected University Agent**
   - Click **Save as New Version**
   - Click **Save**
   - Click **Activate**

#### Setup for Student Success

**STEP 1**:
Reference the [EDU I-DO Help U Feature Guide](https://salesforce.enterprise.slack.com/docs/T9099EMFY/F05ASKTRADV) for links to Post Spin Instructions, Known Issues, and Feature Guides (258.1 Release Notes)

**STEP 2**:
1. Open the **Student Success** app
2. Navigate to **Sofia Sanders Person Account**
3. Drop-down in compact header → **Update Student Data**
4. Refresh the page

**STEP 3**:
1. Open the App Launcher, search for **Shifts**
2. Search for **Adam Ferris** under Service Resources (there will be two)
3. Select the one with the **"Label"** field **"Scheduled Advising Shifts"**
4. Update the following fields:
   - **Start and End Time**: Use today's date
   - **Territory Start Time and Territory End Time**: Match the dates and times entered above
   - **Recurrence End Date**: Set to be in the future
   - **End Date**: Match the new Recurrence End Date
   - **Recurrence Start Date**: Set to today
5. Click **Save**

**STEP 4**:
1. Go to the footer and select **Persona Stage**
2. Select **Student** → Next → Finish

**STEP 5**:
1. Go to the footer and select **Personas**
2. This is where you can select a persona (i.e., **Adam Ferris** or **Sofia Sanders**) to log in from their perspective
3. **Sofia Sanders** will log in to the Education Cloud portal and the Student page variation

### What to Avoid
❌ **Real student data**: Use clearly demo names, IDs, grades (FERPA compliance)
❌ **Actual institution names**: Use fictional university/college names
❌ **Sensitive academic issues**: Keep examples to common challenges (tutoring, advising)
❌ **Complex SIS integration**: Show results, not technical integration details
❌ **Financial aid calculations**: Keep financial aspects simple and conceptual
❌ **Controversial academic topics**: Use neutral examples

### Demo Data Recommendations
- Institution name: Clearly demo ("Demo State University", "Northern Demo College")
- Student names: Diverse, clearly demo ("Alex Student", "Jordan Academic")
- Programs: Common majors (Business, Engineering, Liberal Arts, Sciences)
- Academic stages: Mix of freshman through senior, grad students
- Advisors/Faculty: Various roles (academic advisor, faculty, coach, counselor)
- Grades/GPA: Range of performance levels (2.0-4.0)
- Risk factors: Common issues (attendance, grades, engagement) not sensitive personal issues

---

## Quick Reference Matrix

| Industry | Top Products | Key Message | Primary Narrative | Main Pitfall |
|----------|-------------|-------------|-------------------|--------------|
| Healthcare | Health Cloud, Data Cloud | Patient 360 + Care Coordination | Care Coordinator's Day | Showing PHI/PII |
| Financial Services | FSC, Einstein, Data Cloud | Client 360 + Advisor Productivity | Advisor's Morning | Real financial data |
| Retail | Commerce, Service, Marketing, Data | Unified Customer + Omnichannel | Buy Online, Return In Store | Complex pricing logic |
| Manufacturing | Manufacturing Cloud, Field Service | Visibility + Uptime | Plant Manager Dashboard | Deep ERP integration |
| Public Sector | Public Sector Solutions, Experience | Constituent Experience + Efficiency | Permit Application | Real constituent data |
| Nonprofit | Nonprofit Cloud, Agentforce for Nonprofits | Donor 360 + Program Impact | Development Officer's Day | Real donor data |
| Education | Education Cloud, Experience Cloud | Student 360 + Personalized Support | Student Success Journey | Real student data (FERPA) |

---

## General Principles Across Industries

**Lead with Pain**:

- Every industry has pain points
- State the pain clearly upfront
- Make it visceral ("this costs you $X/day")

**Show Outcomes**:

- What changes for users?
- What metrics improve?
- What does "better" look like?

**Keep Data Simple**:

- Just enough to tell the story
- No unnecessary complexity
- Always realistic but clearly demo

**Mobile Matters**:

- Every industry has mobile workers
- Show mobile experience
- Emphasize accessibility

**Integration = Results**:

- Don't show integration mechanics
- Show the result: "Data from [system] appears here"
- Keep it conceptual

**Compliance = Checkbox**:

- Acknowledge regulatory requirements
- Don't dive into technical controls
- Focus on business outcomes
