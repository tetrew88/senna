"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorInactiveError
    target = ExteriorTarget()
    mothers = (PlaceInactiveError, ExteriorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateError",
        "event": "exterior inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of exterior inactive error",
        "classDescription": "class contained all basic information/functinality of an exterior inactive error"
    }