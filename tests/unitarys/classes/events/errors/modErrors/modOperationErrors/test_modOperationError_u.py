"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModOperationError
    target = ModTarget()
    mothers = (ModOperationEvent, ModError)
    defaultValues = {
        "modAction": "",
        "eventType": "modOperationError",
        "event": "mod operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod operation error",
        "classDescription": "class contained all basic information/functinality of all mod operation error of the core"
    }
