"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTagRemoved
    target = UserTarget()
    mothers = (UserTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "userTagsEvent",
        "event": "user tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tag removed event",
        "classDescription": "class contained all basic information/functinality of a user tag removed event"
    }
