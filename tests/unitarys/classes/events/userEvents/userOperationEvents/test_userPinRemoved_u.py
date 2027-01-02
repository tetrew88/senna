"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPinRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPinRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPinRemoved
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "removePin",
        "eventType": "userOperationEvent",
        "event": "user pin removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user pin removed event",
        "classDescription": "class contained all basic information/functinality of a user pin removed event"
    }
