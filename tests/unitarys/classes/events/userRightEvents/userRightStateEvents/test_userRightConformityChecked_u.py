"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightConformityChecked
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateEvent",
        "event": "user right conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right conformity checked event",
        "classDescription": "class contained all basic information/functinality of a user right conformity checked event"
    }
