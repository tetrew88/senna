"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorLifeCycleEvent
    target = UserMonitorTarget()
    mothers = (MonitorLifeCycleEvent, UserMonitorEvent)
    defaultValues = {
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a user monitor life cycle event"
    }
