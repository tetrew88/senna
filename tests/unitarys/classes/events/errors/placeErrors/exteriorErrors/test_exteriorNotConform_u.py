"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorNotConform
    target = ExteriorTarget()
    mothers = (PlaceNotConform, ExteriorError)
    defaultValues = {
        "eventType": "exteriorError",
        "event": "exterior not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of exterior not conform error",
        "classDescription": "class contained all basic information/functinality of an exterior not conform error"
    }