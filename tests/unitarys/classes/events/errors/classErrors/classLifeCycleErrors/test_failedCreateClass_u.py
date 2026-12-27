"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCreateClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateClass
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed create class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create class error",
        "classDescription": "class contained all basic information/functinality of a failed create class error"
    }
