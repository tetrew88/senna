"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModLifeCycleEvent
    target = ModTarget()
    mothers = (ClassLifeCycleEvent, ModEvent)
    defaultValues = {
        "eventType": "modLifeCycleEvent",
        "event": "mod life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod life cycle event",
        "classDescription": "class contained all basic information/functinality of a mod life cycle event"
    }
