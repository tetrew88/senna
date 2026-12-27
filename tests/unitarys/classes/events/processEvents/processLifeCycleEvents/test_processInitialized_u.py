"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessInitialized
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process initialized event",
        "classDescription": "class contained all basic information/functinality of a process initialized event"
    }
