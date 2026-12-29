"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLocked
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateEvent",
        "event": "user locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user locked event",
        "classDescription": "class contained all basic information/functinality of a user locked event"
    }
