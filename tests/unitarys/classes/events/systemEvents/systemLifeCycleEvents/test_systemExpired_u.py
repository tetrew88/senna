"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemExpired
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system expired event",
        "classDescription": "class contained all basic information/functinality of a system expired event"
    }
