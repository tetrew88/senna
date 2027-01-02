"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightMinimumAgeChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightMinimumAgeChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightMinimumAgeChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightMinimumAgeChanged
    target = UserRightTarget()
    mothers = (UserRightOperationEvent,)
    defaultValues = {
        "userRightAction": "changeMinimumAge",
        "eventType": "userRightOperationEvent",
        "event": "user right minimum age changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right minimum age changed event",
        "classDescription": "class contained all basic information/functinality of a user right minimum age changed event"
    }
