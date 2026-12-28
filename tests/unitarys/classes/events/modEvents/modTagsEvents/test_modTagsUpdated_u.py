"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTagsUpdated
    target = ModTarget()
    mothers = (ModTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "modTagsEvent",
        "event": "mod tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tags updated event",
        "classDescription": "class contained all basic information/functinality of a mod tags updated event"
    }
