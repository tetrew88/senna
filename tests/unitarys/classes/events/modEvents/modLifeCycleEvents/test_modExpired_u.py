"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_modExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModExpired
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "eventType": "modLifeCycleEvent",
        "event": "mod expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod expired event",
        "classDescription": "class contained all basic information/functinality of a mod expired event"
    }
