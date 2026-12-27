"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedInitializeClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeClass
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed initialize class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize class error",
        "classDescription": "class contained all basic information/functinality of a failed initialize class error"
    }
