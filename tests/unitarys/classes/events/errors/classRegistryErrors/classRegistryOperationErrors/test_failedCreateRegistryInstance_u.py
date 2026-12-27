"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedCreateRegistryInstance import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateRegistryInstance_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateRegistryInstance

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateRegistryInstance
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationError,)
    defaultValues = {
        "registryAction": "create",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "failed create registry instance",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create registry instance error",
        "classDescription": "class contained all basic information/functinality of a failed create registry instance error"
    }
