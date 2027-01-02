"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTagsUpdated
    target = ChildModeTarget()
    mothers = (ChildModeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "childModeTagsEvent",
        "event": "child mode tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode tags updated event",
        "classDescription": "class contained all basic information/functinality of a child mode tags updated event"
    }
