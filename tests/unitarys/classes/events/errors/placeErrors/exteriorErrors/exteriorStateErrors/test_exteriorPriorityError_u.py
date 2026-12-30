"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.exteriorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorPriorityError
    target = ExteriorTarget()
    mothers = (PlacePriorityError, ExteriorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "exteriorStateError",
        "event": "exterior priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of exterior priority error",
        "classDescription": "class contained all basic information/functinality of an exterior priority error"
    }