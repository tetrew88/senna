"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightEvent
    target = UserRightTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "userRightEvent",
        "event": "user right event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right event",
        "classDescription": "class contained all basic information/functinality of all user right event of the core"
    }
