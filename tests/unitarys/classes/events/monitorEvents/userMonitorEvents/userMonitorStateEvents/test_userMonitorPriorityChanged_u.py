"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorPriorityChanged
    target = UserMonitorTarget()
    mothers = (MonitorPriorityChanged, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a user monitor priority changed event"
    }
