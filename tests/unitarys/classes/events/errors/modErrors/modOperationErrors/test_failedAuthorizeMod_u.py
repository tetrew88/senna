"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedAuthorizeMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAuthorizeMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAuthorizeMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAuthorizeMod
    target = ModTarget()
    mothers = (ModOperationError,)
    defaultValues = {
        "modAction": "authorize",
        "eventType": "modOperationError",
        "event": "failed authorize mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed authorize mod error",
        "classDescription": "class contained all basic information/functinality of a failed authorize mod error"
    }
