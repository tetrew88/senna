"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCloneClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneClass
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed clone class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone class error",
        "classDescription": "class contained all basic information/functinality of a failed clone class error"
    }
