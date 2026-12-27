"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedDeleteClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteClass
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed delete class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete class error",
        "classDescription": "class contained all basic information/functinality of a failed delete class error"
    }
