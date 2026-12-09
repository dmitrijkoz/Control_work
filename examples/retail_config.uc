var VatRate 20.0;
var StandardStock 10.0;

table([
    Store = table([
        StoreId = 1001.0,
        OpeningHour = 9.0,
        ClosingHour = 21.0
    ]),
    Inventory = table([
        DefaultStock = ^(StandardStock),
        MinimumStock = 2.0
    ]),
    Pricing = table([
        VatPercent = ^(VatRate),
        DiscountLimit = 15.0
    ])
])
