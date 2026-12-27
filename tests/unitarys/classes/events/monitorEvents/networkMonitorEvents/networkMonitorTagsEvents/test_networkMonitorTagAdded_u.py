"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTagAdded
    target = NetworkMonitorTarget()
    mothers = (MonitorTagAdded, NetworkMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "networkMonitorTagsEvent",
        "event": "network monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a network monitor tag added event"
    }
