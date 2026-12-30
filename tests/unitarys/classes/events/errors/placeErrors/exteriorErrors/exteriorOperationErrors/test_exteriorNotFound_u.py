"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.exteriorNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorNotFound
    target = ExteriorTarget()
    mothers = (PlaceNotFound, ExteriorOperationError)
    defaultValues = {
        "placeAction": "search",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "exterior not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of exterior not found error",
        "classDescription": "class contained all basic information/functinality of an exterior not found error"
    }