"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserModificationDenied
    target = UserTarget()
    mothers = (UserStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "userStateEvent",
        "event": "user modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of user modification denied event",
        "classDescription": "class contained all basic information/functinality of a user modification denied event"
    }
