"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTagsEvent
    target = ChildModeTarget()
    mothers = (ClassTagsEvent, ChildModeEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "childModeTagsEvent",
        "event": "child mode tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode tags event",
        "classDescription": "class contained all basic information/functinality of a child mode tags event"
    }
