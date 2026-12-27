"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassEvent
    target = MainClassTarget()
    mothers = (Event,)
    defaultValues = {
        "eventType": "classEvent",
        "event": "class event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class event",
        "classDescription": "class contained all basic information/functinality of all class event of the core"
    }
