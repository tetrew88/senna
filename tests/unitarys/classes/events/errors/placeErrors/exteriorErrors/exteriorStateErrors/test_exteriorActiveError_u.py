"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorActiveError
    target = ExteriorTarget()
    mothers = (PlaceActiveError, ExteriorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateError",
        "event": "exterior active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of exterior active error",
        "classDescription": "class contained all basic information/functinality of an exterior active error"
    }