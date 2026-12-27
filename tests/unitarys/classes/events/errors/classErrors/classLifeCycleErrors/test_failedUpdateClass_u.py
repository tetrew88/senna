"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClass
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed update class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class error",
        "classDescription": "class contained all basic information/functinality of a failed update class error"
    }
