"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessUpdated
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "eventType": "processLifeCycleEvent",
        "event": "process updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process updated event",
        "classDescription": "class contained all basic information/functinality of a process updated event"
    }
