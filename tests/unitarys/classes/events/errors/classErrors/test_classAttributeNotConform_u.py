"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_classAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassAttributeNotConform
    target = MainClassTarget()
    mothers = (ClassError,)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "classError",
        "event": "class attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of class attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a class attribute not conform error"
    }
