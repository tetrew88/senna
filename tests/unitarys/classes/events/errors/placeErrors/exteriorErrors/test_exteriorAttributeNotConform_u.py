"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorAttributeNotConform
    target = ExteriorTarget()
    mothers = (PlaceAttributeNotConform, ExteriorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "exteriorError",
        "event": "exterior attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of exterior attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an exterior attribute not conform error"
    }