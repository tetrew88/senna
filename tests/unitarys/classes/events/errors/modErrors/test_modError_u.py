"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModError
    target = ModTarget()
    mothers = (ModEvent, ClassError)
    defaultValues = {
        "eventType": "modError",
        "event": "mod error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod error",
        "classDescription": "class contained all basic information/functinality of all mod error of the core"
    }
