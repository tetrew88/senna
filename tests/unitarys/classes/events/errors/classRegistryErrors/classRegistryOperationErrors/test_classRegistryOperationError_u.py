"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.classRegistryOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryOperationError
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationEvent, ClassRegistryError)
    defaultValues = {
        "registryAction": "",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "class registry operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class registry operation error",
        "classDescription": "class contained all basic information/functinality of all class registry operation error of the core"
    }
