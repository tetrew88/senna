"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorAccessEvent
    target = UserMonitorTarget()
    mothers = (MonitorAccessEvent, UserMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userMonitorAccessEvent",
        "event": "user monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor access event",
        "classDescription": "class contained all basic information/functinality of a user monitor access event"
    }
