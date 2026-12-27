"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.registryClassNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_registryClassNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RegistryClassNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RegistryClassNotFound
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationError,)
    defaultValues = {
        "registryAction": "search",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "registry class not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of registry class not found error",
        "classDescription": "class contained all basic information/functinality of a registry class not found error"
    }
