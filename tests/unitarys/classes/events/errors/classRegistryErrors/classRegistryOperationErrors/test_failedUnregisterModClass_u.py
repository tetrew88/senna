"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedUnregisterModClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterModClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterModClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterModClass
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationError,)
    defaultValues = {
        "registryAction": "unregister",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "failed unregister mod class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister mod class error",
        "classDescription": "class contained all basic information/functinality of a failed unregister mod class error"
    }
