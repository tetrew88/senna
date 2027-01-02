"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTagRemoved
    target = ChildModeTarget()
    mothers = (ChildModeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "childModeTagsEvent",
        "event": "child mode tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode tag removed event",
        "classDescription": "class contained all basic information/functinality of a child mode tag removed event"
    }
