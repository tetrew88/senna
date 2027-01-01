"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTagAdded
    target = UserRightTarget()
    mothers = (UserRightTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "userRightTagsEvent",
        "event": "user right tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right tag added event",
        "classDescription": "class contained all basic information/functinality of a user right tag added event"
    }
