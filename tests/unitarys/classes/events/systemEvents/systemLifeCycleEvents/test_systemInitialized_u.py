"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemInitialized
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system initialized event",
        "classDescription": "class contained all basic information/functinality of a system initialized event"
    }
