"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorLockedError
    target = ExteriorTarget()
    mothers = (PlaceLockedError, ExteriorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateError",
        "event": "exterior locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of exterior locked error",
        "classDescription": "class contained all basic information/functinality of an exterior locked error"
    }