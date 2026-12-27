"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentEvent
    target = SystemComponentTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "systemComponentEvent",
        "event": "system component event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component event",
        "classDescription": "class contained all basic information/functinality of all system component event of the core"
    }
