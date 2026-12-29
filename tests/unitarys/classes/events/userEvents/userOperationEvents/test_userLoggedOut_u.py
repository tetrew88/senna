"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedOut import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLoggedOut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLoggedOut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLoggedOut
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "logout",
        "eventType": "userOperationEvent",
        "event": "user logged out",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user logged out event",
        "classDescription": "class contained all basic information/functinality of a user logged out event"
    }
