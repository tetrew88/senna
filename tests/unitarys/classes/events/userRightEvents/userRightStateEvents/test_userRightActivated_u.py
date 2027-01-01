"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightActivated
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateEvent",
        "event": "user right activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right activated event",
        "classDescription": "class contained all basic information/functinality of a user right activated event"
    }
