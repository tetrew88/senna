"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modClassUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModClassUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModClassUnregistered
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationEvent,)
    defaultValues = {
        "registryAction": "unregister",
        "registryClassName": "",
        "eventType": "classRegistryOperationEvent",
        "event": "mod class unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod class unregistered event",
        "classDescription": "class contained all basic information/functinality of a mod class unregistered event"
    }
