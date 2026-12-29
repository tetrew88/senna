"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorDisabled
    target = UserMonitorTarget()
    mothers = (MonitorDisabled, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a user monitor disabled event"
    }
