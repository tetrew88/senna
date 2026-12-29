"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorEvent
    target = UserMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "userMonitorEvent",
        "event": "user monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor event",
        "classDescription": "class contained all basic information/functinality of all user monitor event of the core"
    }
