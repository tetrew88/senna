"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorReadOnlyError
    target = ExteriorTarget()
    mothers = (PlaceReadOnlyError, ExteriorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateError",
        "event": "exterior read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of exterior read only error",
        "classDescription": "class contained all basic information/functinality of an exterior read only error"
    }