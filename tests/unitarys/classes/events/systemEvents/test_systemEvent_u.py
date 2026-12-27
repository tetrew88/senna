"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemEvent
    target = SystemTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "systemEvent",
        "event": "system event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system event",
        "classDescription": "class contained all basic information/functinality of all system event of the core"
    }
