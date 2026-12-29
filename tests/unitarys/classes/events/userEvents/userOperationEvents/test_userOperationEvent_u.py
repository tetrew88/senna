"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserOperationEvent
    target = UserTarget()
    mothers = (UserEvent,)
    defaultValues = {
        "userAction": "",
        "eventType": "userOperationEvent",
        "event": "user operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user operation event",
        "classDescription": "class contained all basic information/functinality of all user operation event of the core"
    }
