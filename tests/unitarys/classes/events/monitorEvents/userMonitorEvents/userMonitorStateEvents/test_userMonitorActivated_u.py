"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorActivated
    target = UserMonitorTarget()
    mothers = (MonitorActivated, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor activated event",
        "classDescription": "class contained all basic information/functinality of a user monitor activated event"
    }
