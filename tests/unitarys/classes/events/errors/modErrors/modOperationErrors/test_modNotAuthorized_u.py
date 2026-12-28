"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modNotAuthorized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modNotAuthorized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModNotAuthorized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModNotAuthorized
    target = ModTarget()
    mothers = (ModOperationError,)
    defaultValues = {
        "modAction": "enable",
        "eventType": "modOperationError",
        "event": "mod not authorized",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod not authorized error",
        "classDescription": "class contained all basic information/functinality of a mod not authorized error"
    }
