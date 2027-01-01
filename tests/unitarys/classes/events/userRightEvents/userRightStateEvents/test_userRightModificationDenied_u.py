"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightModificationDenied
    target = UserRightTarget()
    mothers = (UserRightStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "userRightStateEvent",
        "event": "user right modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of user right modification denied event",
        "classDescription": "class contained all basic information/functinality of a user right modification denied event"
    }
