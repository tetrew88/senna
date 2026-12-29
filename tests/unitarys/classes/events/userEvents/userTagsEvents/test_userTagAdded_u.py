"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTagAdded
    target = UserTarget()
    mothers = (UserTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "userTagsEvent",
        "event": "user tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tag added event",
        "classDescription": "class contained all basic information/functinality of a user tag added event"
    }
