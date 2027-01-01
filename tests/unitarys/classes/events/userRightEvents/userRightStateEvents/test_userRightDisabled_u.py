"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightDisabled
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateEvent",
        "event": "user right disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right disabled event",
        "classDescription": "class contained all basic information/functinality of a user right disabled event"
    }
