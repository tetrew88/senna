"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCloneMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneMod
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed clone mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone mod error",
        "classDescription": "class contained all basic information/functinality of a failed clone mod error"
    }
