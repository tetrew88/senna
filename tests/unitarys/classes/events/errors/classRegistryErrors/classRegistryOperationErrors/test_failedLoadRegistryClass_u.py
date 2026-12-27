"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedLoadRegistryClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadRegistryClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadRegistryClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadRegistryClass
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationError,)
    defaultValues = {
        "registryAction": "load",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "failed load registry class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load registry class error",
        "classDescription": "class contained all basic information/functinality of a failed load registry class error"
    }
