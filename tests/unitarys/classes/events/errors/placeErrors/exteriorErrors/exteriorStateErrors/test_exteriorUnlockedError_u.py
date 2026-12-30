"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorUnlockedError
    target = ExteriorTarget()
    mothers = (PlaceUnlockedError, ExteriorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateError",
        "event": "exterior unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of exterior unlocked error",
        "classDescription": "class contained all basic information/functinality of an exterior unlocked error"
    }