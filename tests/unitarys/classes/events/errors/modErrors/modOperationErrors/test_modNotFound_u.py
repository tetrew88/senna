"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_modNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModNotFound
    target = ModTarget()
    mothers = (ModOperationError,)
    defaultValues = {
        "modAction": "search",
        "eventType": "modOperationError",
        "event": "mod not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of mod not found error",
        "classDescription": "class contained all basic information/functinality of a mod not found error"
    }
