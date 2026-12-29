"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorMetadataEvent
    target = UserMonitorTarget()
    mothers = (MonitorMetadataEvent, UserMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userMonitorMetadataEvent",
        "event": "user monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a user monitor metadata event"
    }
