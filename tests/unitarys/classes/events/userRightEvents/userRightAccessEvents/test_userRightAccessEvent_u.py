"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightAccessEvent
    target = UserRightTarget()
    mothers = (ClassAccessEvent, UserRightEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userRightAccessEvent",
        "event": "user right access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right access event",
        "classDescription": "class contained all basic information/functinality of a user right access event"
    }
