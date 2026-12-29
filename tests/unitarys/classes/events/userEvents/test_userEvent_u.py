"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserEvent
    target = UserTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "userEvent",
        "event": "user event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user event",
        "classDescription": "class contained all basic information/functinality of all user event of the core"
    }
