"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_modDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModDisabled
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "disable",
        "eventType": "modOperationEvent",
        "event": "mod disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod disabled event",
        "classDescription": "class contained all basic information/functinality of a mod disabled event"
    }
