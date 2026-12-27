"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassUpdated
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class updated event",
        "classDescription": "class contained all basic information/functinality of a class updated event"
    }
