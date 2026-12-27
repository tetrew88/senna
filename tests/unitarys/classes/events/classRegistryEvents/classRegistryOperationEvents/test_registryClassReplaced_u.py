"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.registryClassReplaced import *
from tests.commons.commonTargetEventTests_u import *

class Test_registryClassReplaced_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RegistryClassReplaced

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RegistryClassReplaced
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationEvent,)
    defaultValues = {
        "registryAction": "register",
        "registryClassName": "",
        "eventType": "classRegistryOperationEvent",
        "event": "registry class replaced",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of registry class replaced event",
        "classDescription": "class contained all basic information/functinality of a registry class replaced event"
    }
