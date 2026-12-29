"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedIn import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLoggedIn_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLoggedIn

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLoggedIn
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "login",
        "eventType": "userOperationEvent",
        "event": "user logged in",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user logged in event",
        "classDescription": "class contained all basic information/functinality of a user logged in event"
    }
