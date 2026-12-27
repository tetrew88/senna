"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassCreated
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "eventType": "classLifeCycleEvent",
        "event": "class created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class created event",
        "classDescription": "class contained all basic information/functinality of a class created event"
    }
