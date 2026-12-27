"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTagRemoved
    target = NetworkMonitorTarget()
    mothers = (MonitorTagRemoved, NetworkMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "networkMonitorTagsEvent",
        "event": "network monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a network monitor tag removed event"
    }
