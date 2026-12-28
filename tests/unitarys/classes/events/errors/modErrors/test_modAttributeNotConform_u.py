"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAttributeNotConform
    target = ModTarget()
    mothers = (ClassAttributeNotConform, ModError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "modError",
        "event": "mod attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of mod attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a mod attribute not conform error"
    }
