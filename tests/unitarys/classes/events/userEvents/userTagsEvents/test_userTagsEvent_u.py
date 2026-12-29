"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTagsEvent
    target = UserTarget()
    mothers = (ClassTagsEvent, UserEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userTagsEvent",
        "event": "user tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tags event",
        "classDescription": "class contained all basic information/functinality of a user tags event"
    }
