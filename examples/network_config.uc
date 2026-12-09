var ApiPort 8080.0;
var RetryCount 3.0;

table([
    Server = table([
        Port = ^(ApiPort),
        TimeoutSeconds = 2.5
    ]),
    RetryPolicy = table([
        Count = ^(RetryCount),
        DelaySeconds = 0.5
    ])
])
