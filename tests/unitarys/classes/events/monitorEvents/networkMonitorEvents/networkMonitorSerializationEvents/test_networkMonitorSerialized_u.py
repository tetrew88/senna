"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorSerialized
    target = NetworkMonitorTarget()
    mothers = (MonitorSerialized, NetworkMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationEvent",
        "event": "network monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a network monitor serialized event"
    }
