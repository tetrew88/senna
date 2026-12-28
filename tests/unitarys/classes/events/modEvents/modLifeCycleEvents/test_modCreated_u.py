"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModCreated
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "eventType": "modLifeCycleEvent",
        "event": "mod created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod created event",
        "classDescription": "class contained all basic information/functinality of a mod created event"
    }
