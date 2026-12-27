"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassLifeCycleEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class life cycle event",
        "classDescription": "class contained all basic information/functinality of a class life cycle event"
    }
