"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modClassRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModClassRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModClassRegistered
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationEvent,)
    defaultValues = {
        "registryAction": "register",
        "registryClassName": "",
        "eventType": "classRegistryOperationEvent",
        "event": "mod class registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod class registered event",
        "classDescription": "class contained all basic information/functinality of a mod class registered event"
    }
