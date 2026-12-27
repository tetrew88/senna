"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentInitialized
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component initialized event",
        "classDescription": "class contained all basic information/functinality of a system component initialized event"
    }
