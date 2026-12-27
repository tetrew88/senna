"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessCreated
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process created event",
        "classDescription": "class contained all basic information/functinality of a process created event"
    }
