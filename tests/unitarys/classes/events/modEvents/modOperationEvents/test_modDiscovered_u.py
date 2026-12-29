"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModDiscovered
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "search",
        "eventType": "modOperationEvent",
        "event": "mod discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod discovered event",
        "classDescription": "class contained all basic information/functinality of a mod discovered event"
    }
