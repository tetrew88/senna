"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorExpired
    target = UserMonitorTarget()
    mothers = (MonitorExpired, UserMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor expired event",
        "classDescription": "class contained all basic information/functinality of a user monitor expired event"
    }
