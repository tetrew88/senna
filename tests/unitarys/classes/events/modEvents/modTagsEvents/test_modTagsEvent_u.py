"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTagsEvent
    target = ModTarget()
    mothers = (ClassTagsEvent, ModEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "modTagsEvent",
        "event": "mod tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tags event",
        "classDescription": "class contained all basic information/functinality of a mod tags event"
    }
