"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageAttributeNotConform
    target = ElementStorageTarget()
    mothers = (ClassAttributeNotConform, ElementStorageError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "elementStorageError",
        "event": "element storage attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of element storage attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an element storage attribute not conform error"
    }