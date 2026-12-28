"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedEnableMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedEnableMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedEnableMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedEnableMod
    target = ModTarget()
    mothers = (ModOperationError,)
    defaultValues = {
        "modAction": "enable",
        "eventType": "modOperationError",
        "event": "failed enable mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed enable mod error",
        "classDescription": "class contained all basic information/functinality of a failed enable mod error"
    }
