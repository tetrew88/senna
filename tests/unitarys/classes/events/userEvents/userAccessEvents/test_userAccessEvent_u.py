"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserAccessEvent
    target = UserTarget()
    mothers = (ClassAccessEvent, UserEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userAccessEvent",
        "event": "user access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user access event",
        "classDescription": "class contained all basic information/functinality of a user access event"
    }
