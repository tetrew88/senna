"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorMetadataEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorMetadataEvent, NetworkMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkMonitorMetadataEvent",
        "event": "network monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a network monitor metadata event"
    }
