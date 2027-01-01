"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTagsEvent
    target = UserRightTarget()
    mothers = (ClassTagsEvent, UserRightEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userRightTagsEvent",
        "event": "user right tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right tags event",
        "classDescription": "class contained all basic information/functinality of a user right tags event"
    }
