"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserConformityChecked
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateEvent",
        "event": "user conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user conformity checked event",
        "classDescription": "class contained all basic information/functinality of a user conformity checked event"
    }
