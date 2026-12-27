"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentExpired
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component expired event",
        "classDescription": "class contained all basic information/functinality of a system component expired event"
    }
