"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStateEvent
    target = UserMonitorTarget()
    mothers = (MonitorStateEvent, UserMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor state event",
        "classDescription": "class contained all basic information/functinality of a user monitor state event"
    }
