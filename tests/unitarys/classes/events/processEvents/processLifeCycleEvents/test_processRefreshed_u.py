"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_processRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessRefreshed
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process refreshed event",
        "classDescription": "class contained all basic information/functinality of a process refreshed event"
    }
