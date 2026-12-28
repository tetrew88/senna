"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedDisableMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableMod
    target = ModTarget()
    mothers = (ModOperationError,)
    defaultValues = {
        "modAction": "disable",
        "eventType": "modOperationError",
        "event": "failed disable mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable mod error",
        "classDescription": "class contained all basic information/functinality of a failed disable mod error"
    }
