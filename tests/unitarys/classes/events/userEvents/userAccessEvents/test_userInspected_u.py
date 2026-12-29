"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_userInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserInspected
    target = UserTarget()
    mothers = (UserAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userAccessEvent",
        "event": "user inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user inspected event",
        "classDescription": "class contained all basic information/functinality of a user inspected event"
    }
