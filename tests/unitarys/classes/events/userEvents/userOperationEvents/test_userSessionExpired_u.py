"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSessionExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSessionExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSessionExpired
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "expire",
        "eventType": "userOperationEvent",
        "event": "user session expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user session expired event",
        "classDescription": "class contained all basic information/functinality of a user session expired event"
    }
