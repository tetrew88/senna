"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserActivated
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateEvent",
        "event": "user activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user activated event",
        "classDescription": "class contained all basic information/functinality of a user activated event"
    }
