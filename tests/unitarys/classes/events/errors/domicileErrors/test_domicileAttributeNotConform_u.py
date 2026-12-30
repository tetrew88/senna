"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileAttributeNotConform
    target = DomicileTarget()
    mothers = (ClassAttributeNotConform, DomicileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "domicileError",
        "event": "domicile attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of domicile attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a domicile attribute not conform error"
    }