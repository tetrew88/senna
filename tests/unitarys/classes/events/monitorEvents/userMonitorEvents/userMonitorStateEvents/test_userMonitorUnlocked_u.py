"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorUnlocked
    target = UserMonitorTarget()
    mothers = (MonitorUnlocked, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a user monitor unlocked event"
    }
