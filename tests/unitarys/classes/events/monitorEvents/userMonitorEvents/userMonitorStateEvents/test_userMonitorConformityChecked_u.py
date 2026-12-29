"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorConformityChecked
    target = UserMonitorTarget()
    mothers = (MonitorConformityChecked, UserMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a user monitor conformity checked event"
    }
