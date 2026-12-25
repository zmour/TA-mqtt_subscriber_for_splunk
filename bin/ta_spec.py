"""API description of this add-on, read by ta_core."""
ADDON = "TA-mqtt_subscriber_for_splunk"
ROOT = "ta_mqtt_subscriber_for_splunk"
STREAMS = {'mqtt_subscriber_subscribe': {'sourcetype': 'mqtt:message',
                               'spec': {'handler': 'mqtt', 'url': 'mqtt', 'time': 'received'}}}
