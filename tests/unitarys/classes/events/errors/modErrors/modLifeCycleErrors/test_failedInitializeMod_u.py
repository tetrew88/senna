"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedInitializeMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeMod
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed initialize mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize mod error",
        "classDescription": "class contained all basic information/functinality of a failed initialize mod error"
    }
