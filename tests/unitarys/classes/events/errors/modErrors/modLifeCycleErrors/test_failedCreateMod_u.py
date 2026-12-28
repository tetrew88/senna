"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCreateMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateMod
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed create mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create mod error",
        "classDescription": "class contained all basic information/functinality of a failed create mod error"
    }
