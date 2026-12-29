"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPasswordChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPasswordChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPasswordChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPasswordChanged
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "changePassword",
        "eventType": "userOperationEvent",
        "event": "user password changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user password changed event",
        "classDescription": "class contained all basic information/functinality of a user password changed event"
    }
