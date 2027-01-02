"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSessionLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSessionLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSessionLocked
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "session locked",
        "eventType": "userOperationEvent",
        "event": "user session locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user session locked event",
        "classDescription": "class contained all basic information/functinality of a user session locked event"
    }
