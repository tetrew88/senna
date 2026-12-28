"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModUpdated
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "eventType": "modLifeCycleEvent",
        "event": "mod updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod updated event",
        "classDescription": "class contained all basic information/functinality of a mod updated event"
    }
