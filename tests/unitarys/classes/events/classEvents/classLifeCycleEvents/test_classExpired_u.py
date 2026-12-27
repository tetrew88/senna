"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_classExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassExpired
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class expired event",
        "classDescription": "class contained all basic information/functinality of a class expired event"
    }
