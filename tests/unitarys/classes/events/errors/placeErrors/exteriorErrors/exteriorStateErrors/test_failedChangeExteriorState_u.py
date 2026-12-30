"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedChangeExteriorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExteriorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExteriorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExteriorState
    target = ExteriorTarget()
    mothers = (FailedChangePlaceState, ExteriorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "exteriorStateError",
        "event": "failed change exterior state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change exterior state error",
        "classDescription": "class contained all basic information/functinality of a failed change exterior state error"
    }