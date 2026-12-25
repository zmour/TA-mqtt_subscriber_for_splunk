[mqtt_subscriber_subscribe://<name>]
account = Account to use for this input.
client_name = Unique on the broker (Default: splunk-1)
index = (Default: default)
interval = Time between two polls, in seconds. (Default: 300)
listen_seconds = Less than the interval (Default: 45)
lookback_hours = History collected by the first poll only. (Default: 24)
topics = With commas, for example plant/+/temp,building/#
python.required = 3.9, 3.13
* For Python scripts only, selects which Python version to use.
* Set to "3.9" to use the Python 3.9 version.
* Set to "3.13" to use the Python 3.13 version.
* Optional.
* Default: not set
