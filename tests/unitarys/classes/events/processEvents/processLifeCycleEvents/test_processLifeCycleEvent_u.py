"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessLifeCycleEvent
    target = ProcessTarget()
    mothers = (ClassLifeCycleEvent, ProcessEvent)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process life cycle event",
        "classDescription": "class contained all basic information/functinality of a process life cycle event"
    }
