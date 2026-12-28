"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedUpdateMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMod
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed update mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod error",
        "classDescription": "class contained all basic information/functinality of a failed update mod error"
    }
