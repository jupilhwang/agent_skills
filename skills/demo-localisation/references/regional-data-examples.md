# Regional Demo Data Examples

Sample data structures and examples for different regions to help create realistic regional demos.

## Table of contents

- [United States (US)](#united-states-us)
- [United Kingdom (UK)](#united-kingdom-uk)
- [Germany (DE)](#germany-de)
- [France (FR)](#france-fr)
- [Japan (JP)](#japan-jp)
- [Australia (AU)](#australia-au)
- [Canada (CA)](#canada-ca)
- [Data Generation Tools](#data-generation-tools)
- [Best Practices](#best-practices)
- [Resources](#resources)

## United States (US)

### Address Format
```
Street: 123 Main Street, Suite 400
City: San Francisco
State: CA
Postal Code: 94102
Country: United States
```

### Sample Account (Apex)
```apex
Account usAccount = new Account(
    Name = 'Acme Corporation',
    BillingStreet = '350 Mission Street, Floor 3',
    BillingCity = 'San Francisco',
    BillingState = 'CA',
    BillingPostalCode = '94105',
    BillingCountry = 'United States',
    Phone = '+1 (415) 555-1234',
    Website = 'www.acme.com',
    Industry = 'Technology'
);
```

### Sample Contact (Apex)
```apex
Contact usContact = new Contact(
    FirstName = 'John',
    LastName = 'Smith',
    Email = 'john.smith@acme.com',
    Phone = '+1 (415) 555-1234',
    MailingStreet = '789 Market Street, Apt 12',
    MailingCity = 'San Francisco',
    MailingState = 'CA',
    MailingPostalCode = '94103',
    MailingCountry = 'United States',
    Social_Security_Number__c = '123-45-6789'  // Custom field
);
```

### Key Fields
- **SSN**: 123-45-6789 (9 digits, XXX-XX-XXXX format)
- **ZIP Code**: 5 digits or 9 digits (12345-6789)
- **Phone**: +1 (XXX) XXX-XXXX
- **State**: 2-letter code (CA, NY, TX)

---

## United Kingdom (UK)

### Address Format
```
Street: 123 High Street
City: London
County: Greater London
Postal Code: SW1A 1AA
Country: United Kingdom
```

### Sample Account (Apex)
```apex
Account ukAccount = new Account(
    Name = 'Acme Ltd',
    BillingStreet = '1 Parliament Square',
    BillingCity = 'London',
    BillingState = 'Greater London',  // or use County
    BillingPostalCode = 'SW1A 1AA',
    BillingCountry = 'United Kingdom',
    Phone = '+44 20 7123 4567',
    Website = 'www.acme.co.uk',
    Industry = 'Technology',
    VAT_Number__c = 'GB123456789'  // Custom field
);
```

### Sample Contact (Apex)
```apex
Contact ukContact = new Contact(
    FirstName = 'James',
    LastName = 'Wilson',
    Email = 'james.wilson@acme.co.uk',
    Phone = '+44 20 7123 4567',
    MobilePhone = '+44 7700 900123',
    MailingStreet = '10 Downing Street',
    MailingCity = 'London',
    MailingState = 'Greater London',
    MailingPostalCode = 'SW1A 2AA',
    MailingCountry = 'United Kingdom',
    National_Insurance_Number__c = 'AB123456C'  // Custom field
);
```

### Key Fields
- **NI Number**: AB123456C (2 letters, 6 digits, 1 letter)
- **Postcode**: SW1A 1AA (alphanumeric, space in middle)
- **Phone**: +44 XX XXXX XXXX or +44 XXXX XXX XXX
- **Mobile**: +44 7XXX XXXXXX
- **VAT Number**: GB123456789

---

## Germany (DE)

### Address Format
```
Street: Hauptstraße 1
Postal Code: 80331
City: München
Country: Germany
```

### Sample Account (Apex)
```apex
Account deAccount = new Account(
    Name = 'Müller GmbH',
    BillingStreet = 'Unter den Linden 1',
    BillingCity = 'Berlin',
    BillingState = 'Berlin',  // Bundesland
    BillingPostalCode = '10117',
    BillingCountry = 'Germany',
    Phone = '+49 30 12345678',
    Website = 'www.mueller.de',
    Industry = 'Manufacturing',
    VAT_Number__c = 'DE123456789',  // Custom field
    Tax_ID__c = '12345678901'  // Steuer-ID (11 digits)
);
```

### Sample Contact (Apex)
```apex
Contact deContact = new Contact(
    FirstName = 'Hans',
    LastName = 'Schmidt',
    Email = 'hans.schmidt@mueller.de',
    Phone = '+49 30 12345678',
    MobilePhone = '+49 151 12345678',
    MailingStreet = 'Friedrichstraße 100',
    MailingCity = 'Berlin',
    MailingState = 'Berlin',
    MailingPostalCode = '10117',
    MailingCountry = 'Germany',
    Tax_ID__c = '12345678901'  // Steuer-ID
);
```

### Key Fields
- **Steuer-ID**: 11 digits (12345678901)
- **PLZ** (Postal Code): 5 digits (80331)
- **Phone**: +49 XX XXXXXXXX
- **Mobile**: +49 1XX XXXXXXXX
- **VAT Number**: DE123456789

### Special Considerations
- GDPR compliance is critical
- Address format: PLZ before city
- Umlauts in names (ä, ö, ü, ß)

---

## France (FR)

### Address Format
```
Street: 123 Rue de Rivoli
Postal Code: 75001
City: Paris
Country: France
```

### Sample Account (Apex)
```apex
Account frAccount = new Account(
    Name = 'Société Acme SA',
    BillingStreet = '10 Avenue des Champs-Élysées',
    BillingCity = 'Paris',
    BillingPostalCode = '75008',
    BillingCountry = 'France',
    Phone = '+33 1 42 12 34 56',
    Website = 'www.acme.fr',
    Industry = 'Retail',
    SIRET_Number__c = '12345678901234',  // Custom field - 14 digits
    VAT_Number__c = 'FR12345678901'
);
```

### Sample Contact (Apex)
```apex
Contact frContact = new Contact(
    FirstName = 'Marie',
    LastName = 'Dubois',
    Email = 'marie.dubois@acme.fr',
    Phone = '+33 1 42 12 34 56',
    MobilePhone = '+33 6 12 34 56 78',
    MailingStreet = '1 Rue de la Paix',
    MailingCity = 'Paris',
    MailingPostalCode = '75002',
    MailingCountry = 'France'
);
```

### Key Fields
- **SIRET**: 14 digits (company registration)
- **Code Postal**: 5 digits (75001)
- **Phone**: +33 X XX XX XX XX
- **Mobile**: +33 6 XX XX XX XX
- **VAT Number**: FRXXXXXXXXXXX

---

## Japan (JP)

### Address Format (Note: Reversed hierarchy)
```
Postal Code: 〒100-0001
Prefecture: Tokyo
City: Chiyoda-ku
Street: 1-1-1 Chiyoda
Building: Acme Building 5F
Country: Japan
```

### Sample Account (Apex)
```apex
Account jpAccount = new Account(
    Name = '株式会社アクメ',  // Acme Corporation in Japanese
    BillingStreet = '千代田1-1-1 アクメビル5F',
    BillingCity = '千代田区',
    BillingState = '東京都',  // Tokyo Prefecture
    BillingPostalCode = '100-0001',
    BillingCountry = 'Japan',
    Phone = '+81 3-1234-5678',
    Website = 'www.acme.co.jp',
    Industry = 'Technology'
);
```

### Sample Contact (Apex)
```apex
Contact jpContact = new Contact(
    LastName = '田中',  // Tanaka (family name first in Japan)
    FirstName = '太郎',  // Taro
    Email = 'tanaka.taro@acme.co.jp',
    Phone = '+81 3-1234-5678',
    MobilePhone = '+81 90-1234-5678',
    MailingStreet = '千代田1-2-3',
    MailingCity = '千代田区',
    MailingState = '東京都',
    MailingPostalCode = '100-0002',
    MailingCountry = 'Japan'
);
```

### Key Fields
- **Postal Code**: XXX-XXXX format (7 digits with hyphen)
- **Phone**: +81 X-XXXX-XXXX
- **Mobile**: +81 90-XXXX-XXXX or +81 80-XXXX-XXXX
- **Name Order**: Family name first (田中 太郎)

### Special Considerations
- Address hierarchy: Prefecture → City → District → Street
- Name order: Family name before given name
- Company suffix: 株式会社 (Kabushiki Kaisha / Corp)
- Building/floor info important in addresses

---

## Australia (AU)

### Address Format
```
Street: 123 Collins Street
Suburb: Melbourne
State: VIC
Postcode: 3000
Country: Australia
```

### Sample Account (Apex)
```apex
Account auAccount = new Account(
    Name = 'Acme Pty Ltd',
    BillingStreet = '1 Macquarie Place',
    BillingCity = 'Sydney',
    BillingState = 'NSW',
    BillingPostalCode = '2000',
    BillingCountry = 'Australia',
    Phone = '+61 2 1234 5678',
    Website = 'www.acme.com.au',
    Industry = 'Financial Services',
    ABN__c = '12 345 678 901'  // Australian Business Number
);
```

### Sample Contact (Apex)
```apex
Contact auContact = new Contact(
    FirstName = 'Sarah',
    LastName = 'Thompson',
    Email = 'sarah.thompson@acme.com.au',
    Phone = '+61 2 1234 5678',
    MobilePhone = '+61 412 345 678',
    MailingStreet = '100 George Street',
    MailingCity = 'Sydney',
    MailingState = 'NSW',
    MailingPostalCode = '2000',
    MailingCountry = 'Australia'
);
```

### Key Fields
- **ABN**: 11 digits (12 345 678 901)
- **Postcode**: 4 digits (2000)
- **Phone**: +61 X XXXX XXXX
- **Mobile**: +61 4XX XXX XXX
- **State**: NSW, VIC, QLD, SA, WA, TAS, NT, ACT

---

## Canada (CA)

### Address Format
```
Street: 123 King Street West, Suite 200
City: Toronto
Province: ON
Postal Code: M5H 1A1
Country: Canada
```

### Sample Account (Apex)
```apex
Account caAccount = new Account(
    Name = 'Acme Inc.',
    BillingStreet = '1 Front Street West',
    BillingCity = 'Toronto',
    BillingState = 'ON',
    BillingPostalCode = 'M5J 1A1',
    BillingCountry = 'Canada',
    Phone = '+1 (416) 555-1234',
    Website = 'www.acme.ca',
    Industry = 'Technology'
);
```

### Sample Contact (Apex)
```apex
Contact caContact = new Contact(
    FirstName = 'Jean',
    LastName = 'Tremblay',
    Email = 'jean.tremblay@acme.ca',
    Phone = '+1 (416) 555-1234',
    MobilePhone = '+1 (416) 555-5678',
    MailingStreet = '100 Queen Street West',
    MailingCity = 'Toronto',
    MailingState = 'ON',
    MailingPostalCode = 'M5H 2N2',
    MailingCountry = 'Canada',
    SIN__c = '123-456-789'  // Social Insurance Number (custom field)
);
```

### Key Fields
- **SIN**: 123-456-789 (9 digits)
- **Postal Code**: A1A 1A1 (alternating letter-number)
- **Phone**: +1 (XXX) XXX-XXXX
- **Province**: ON, QC, BC, AB, etc.

### Special Considerations
- Bilingual (English/French) especially in Quebec
- Date format: YYYY-MM-DD (ISO standard)

---

## Data Generation Tools

### Using CLI to Import Regional Data

```bash
# Create data plan file
cat > data/uk-accounts.json << EOF
{
  "records": [{
    "attributes": {"type": "Account"},
    "Name": "Acme Ltd",
    "BillingStreet": "10 Downing Street",
    "BillingCity": "London",
    "BillingPostalCode": "SW1A 2AA",
    "BillingCountry": "United Kingdom",
    "Phone": "+44 20 7123 4567"
  }]
}
EOF

# Import
sf data import tree -p data/uk-accounts.json
```

### Anonymous Apex for Bulk Data

```apex
// Create 10 UK accounts
List<Account> ukAccounts = new List<Account>();
for (Integer i = 1; i <= 10; i++) {
    ukAccounts.add(new Account(
        Name = 'UK Company ' + i + ' Ltd',
        BillingCity = 'London',
        BillingPostalCode = 'SW1A ' + i + 'AA',
        BillingCountry = 'United Kingdom',
        Phone = '+44 20 7123 ' + String.valueOf(1000 + i)
    ));
}
insert ukAccounts;
System.debug(ukAccounts.size() + ' UK accounts created');
```

---

## Best Practices

1. **Use realistic formats**: Match actual regional patterns
2. **Test with real data**: Use actual postcodes, phone formats
3. **Respect privacy**: Don't use real personal information
4. **Validate fields**: Add validation rules for regional formats
5. **Consider languages**: Include non-ASCII characters where appropriate
6. **Document assumptions**: Keep track of regional customizations

---

## Resources

- [Faker.js for test data](https://fakerjs.dev/)
- [Random address generators by country](https://www.fakeaddressgenerator.com/)
- [International phone formats](https://en.wikipedia.org/wiki/List_of_country_calling_codes)
