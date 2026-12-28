"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModExpiredError
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "mod expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of mod expired error",
        "classDescription": "class contained all basic information/functinality of a mod expired error"
    }
