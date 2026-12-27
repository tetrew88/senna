"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemLifeCycleEvent
    target = SystemTarget()
    mothers = (ClassLifeCycleEvent, SystemEvent)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system life cycle event",
        "classDescription": "class contained all basic information/functinality of a system life cycle event"
    }
