"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryEvent
    target = ClassRegistryTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "classRegistryEvent",
        "event": "class registry event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class registry event",
        "classDescription": "class contained all basic information/functinality of all class registry event of the core"
    }
