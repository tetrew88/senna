"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModInitialized
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "eventType": "modLifeCycleEvent",
        "event": "mod initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod initialized event",
        "classDescription": "class contained all basic information/functinality of a mod initialized event"
    }
