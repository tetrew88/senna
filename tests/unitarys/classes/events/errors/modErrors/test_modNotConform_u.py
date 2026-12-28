"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_modNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModNotConform
    target = ModTarget()
    mothers = (ClassNotConform, ModError)
    defaultValues = {
        "eventType": "modError",
        "event": "mod not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of mod not conform error",
        "classDescription": "class contained all basic information/functinality of a mod not conform error"
    }
