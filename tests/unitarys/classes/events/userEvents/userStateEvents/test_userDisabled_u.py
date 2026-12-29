"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_userDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserDisabled
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateEvent",
        "event": "user disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user disabled event",
        "classDescription": "class contained all basic information/functinality of a user disabled event"
    }
