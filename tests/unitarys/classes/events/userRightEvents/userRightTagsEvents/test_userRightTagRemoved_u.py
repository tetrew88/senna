"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTagRemoved
    target = UserRightTarget()
    mothers = (UserRightTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "userRightTagsEvent",
        "event": "user right tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right tag removed event",
        "classDescription": "class contained all basic information/functinality of a user right tag removed event"
    }
