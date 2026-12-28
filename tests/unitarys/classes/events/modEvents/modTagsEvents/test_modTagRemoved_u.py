"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTagRemoved
    target = ModTarget()
    mothers = (ModTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "modTagsEvent",
        "event": "mod tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tag removed event",
        "classDescription": "class contained all basic information/functinality of a mod tag removed event"
    }
