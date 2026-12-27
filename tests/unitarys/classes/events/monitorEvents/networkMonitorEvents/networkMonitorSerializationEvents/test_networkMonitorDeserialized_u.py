"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorDeserialized
    target = NetworkMonitorTarget()
    mothers = (MonitorDeserialized, NetworkMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationEvent",
        "event": "network monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a network monitor deserialized event"
    }
