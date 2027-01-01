"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightInspected
    target = UserRightTarget()
    mothers = (UserRightAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userRightAccessEvent",
        "event": "user right inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right inspected event",
        "classDescription": "class contained all basic information/functinality of a user right inspected event"
    }
