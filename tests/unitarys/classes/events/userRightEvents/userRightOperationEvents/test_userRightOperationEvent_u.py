"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightOperationEvent
    target = UserRightTarget()
    mothers = (UserRightEvent,)
    defaultValues = {
        "userRightAction": "",
        "eventType": "userRightOperationEvent",
        "event": "user right operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right operation event",
        "classDescription": "class contained all basic information/functinality of all user right operation event of the core"
    }
