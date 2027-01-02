"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPersonChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPersonChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPersonChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPersonChanged
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "changedUserPersonName": "",
        "changedUserPersonState": "",
        "userAction": "changePerson",
        "eventType": "userOperationEvent",
        "event": "user person changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user person changed event",
        "classDescription": "class contained all basic information/functinality of a user person changed event"
    }
