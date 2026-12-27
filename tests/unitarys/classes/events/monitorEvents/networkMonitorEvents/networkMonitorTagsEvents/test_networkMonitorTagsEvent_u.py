"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTagsEvent
    target = NetworkMonitorTarget()
    mothers = (MonitorTagsEvent, NetworkMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkMonitorTagsEvent",
        "event": "network monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor tags event",
        "classDescription": "class contained all basic information/functinality of a network monitor tags event"
    }
