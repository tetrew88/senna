"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTagAdded
    target = ChildModeTarget()
    mothers = (ChildModeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "childModeTagsEvent",
        "event": "child mode tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode tag added event",
        "classDescription": "class contained all basic information/functinality of a child mode tag added event"
    }
