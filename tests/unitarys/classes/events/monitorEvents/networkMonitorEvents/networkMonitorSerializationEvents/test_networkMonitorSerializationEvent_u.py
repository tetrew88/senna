"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorSerializationEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorSerializationEvent, NetworkMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkMonitorSerializationEvent",
        "event": "network monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a network monitor serialization event"
    }
