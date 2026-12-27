"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTagsUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorTagsUpdated, NetworkMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "networkMonitorTagsEvent",
        "event": "network monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor tags updated event"
    }
