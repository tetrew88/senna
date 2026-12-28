"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTagAdded
    target = ModTarget()
    mothers = (ModTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "modTagsEvent",
        "event": "mod tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tag added event",
        "classDescription": "class contained all basic information/functinality of a mod tag added event"
    }
