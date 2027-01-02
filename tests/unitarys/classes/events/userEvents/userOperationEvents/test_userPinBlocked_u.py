"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinBlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPinBlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPinBlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPinBlocked
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "unlockSessionWithPin",
        "eventType": "userOperationEvent",
        "event": "user pin blocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user pin blocked event",
        "classDescription": "class contained all basic information/functinality of a user pin blocked event"
    }
