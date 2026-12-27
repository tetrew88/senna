"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_classDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassDeleted
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class deleted event",
        "classDescription": "class contained all basic information/functinality of a class deleted event"
    }
