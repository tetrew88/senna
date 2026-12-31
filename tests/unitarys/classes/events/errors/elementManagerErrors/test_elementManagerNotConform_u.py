"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerNotConform
    target = ElementManagerTarget()
    mothers = (ClassNotConform, ElementManagerError)
    defaultValues = {
        "eventType": "elementManagerError",
        "event": "element manager not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of element manager not conform error",
        "classDescription": "class contained all basic information/functinality of an element manager not conform error"
    }