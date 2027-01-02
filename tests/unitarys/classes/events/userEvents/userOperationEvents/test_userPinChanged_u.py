"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPinChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPinChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPinChanged
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "changePin",
        "eventType": "userOperationEvent",
        "event": "user pin changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user pin changed event",
        "classDescription": "class contained all basic information/functinality of a user pin changed event"
    }
