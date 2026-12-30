"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorStateError
    target = ExteriorTarget()
    mothers = (PlaceStateError, ExteriorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "exteriorStateError",
        "event": "exterior state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior state error",
        "classDescription": "class contained all basic information/functinality of all exterior state error of the core"
    }