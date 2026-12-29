"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userCategoryChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userCategoryChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserCategoryChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserCategoryChanged
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "changeCategory",
        "eventType": "userOperationEvent",
        "event": "user category changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user category changed event",
        "classDescription": "class contained all basic information/functinality of a user category changed event"
    }
