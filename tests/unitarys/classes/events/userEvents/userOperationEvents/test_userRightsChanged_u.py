"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userRightsChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightsChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightsChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightsChanged
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "changedUserRightName": "",
        "changedUserRightState": "",
        "userAction": "changeRights",
        "eventType": "userOperationEvent",
        "event": "user rights changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user rights changed event",
        "classDescription": "class contained all basic information/functinality of a user rights changed event"
    }
