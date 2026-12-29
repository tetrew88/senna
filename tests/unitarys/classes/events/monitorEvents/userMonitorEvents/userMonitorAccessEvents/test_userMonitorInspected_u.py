"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorInspected
    target = UserMonitorTarget()
    mothers = (MonitorInspected, UserMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userMonitorAccessEvent",
        "event": "user monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a user monitor inspected event"
    }
