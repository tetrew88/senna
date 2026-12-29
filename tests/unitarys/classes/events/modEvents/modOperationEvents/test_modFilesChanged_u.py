"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_modFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModFilesChanged
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "check",
        "eventType": "modOperationEvent",
        "event": "mod files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod files changed event",
        "classDescription": "class contained all basic information/functinality of a mod files changed event"
    }
