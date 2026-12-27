"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_classInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassInitialized
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class initialized event",
        "classDescription": "class contained all basic information/functinality of a class initialized event"
    }
