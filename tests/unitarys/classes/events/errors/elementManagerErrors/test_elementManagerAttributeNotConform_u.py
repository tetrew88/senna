"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerAttributeNotConform
    target = ElementManagerTarget()
    mothers = (ClassAttributeNotConform, ElementManagerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "elementManagerError",
        "event": "element manager attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of element manager attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an element manager attribute not conform error"
    }