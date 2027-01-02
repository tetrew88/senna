"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeAttributeNotConform
    target = ChildModeTarget()
    mothers = (ClassAttributeNotConform, ChildModeError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "childModeError",
        "event": "child mode attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of child mode attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a child mode attribute not conform error"
    }
