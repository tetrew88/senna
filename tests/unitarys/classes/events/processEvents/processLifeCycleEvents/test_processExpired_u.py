"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_processExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessExpired
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process expired event",
        "classDescription": "class contained all basic information/functinality of a process expired event"
    }
