"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorInitialized
    target = UserMonitorTarget()
    mothers = (MonitorInitialized, UserMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a user monitor initialized event"
    }
