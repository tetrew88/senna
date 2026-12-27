"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.classRegistryOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryOperationEvent
    target = ClassRegistryTarget()
    mothers = (ClassRegistryEvent,)
    defaultValues = {
        "registryAction": "",
        "registryClassName": "",
        "eventType": "classRegistryOperationEvent",
        "event": "class registry operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class registry operation event",
        "classDescription": "class contained all basic information/functinality of all class registry operation event of the core"
    }
