"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedRegisterModClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterModClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterModClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterModClass
    target = ClassRegistryTarget()
    mothers = (ClassRegistryOperationError,)
    defaultValues = {
        "registryAction": "register",
        "registryClassName": "",
        "eventType": "classRegistryOperationError",
        "event": "failed register mod class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register mod class error",
        "classDescription": "class contained all basic information/functinality of a failed register mod class error"
    }
