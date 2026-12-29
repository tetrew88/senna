"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorLocked
    target = UserMonitorTarget()
    mothers = (MonitorLocked, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor locked event",
        "classDescription": "class contained all basic information/functinality of a user monitor locked event"
    }
