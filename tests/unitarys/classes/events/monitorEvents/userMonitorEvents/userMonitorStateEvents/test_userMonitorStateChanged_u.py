"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStateChanged
    target = UserMonitorTarget()
    mothers = (MonitorStateChanged, UserMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a user monitor state changed event"
    }
