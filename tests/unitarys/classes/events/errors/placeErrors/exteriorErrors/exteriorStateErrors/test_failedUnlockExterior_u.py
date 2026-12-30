"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedUnlockExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockExterior
    target = ExteriorTarget()
    mothers = (FailedUnlockPlace, ExteriorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateError",
        "event": "failed unlock exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock exterior error",
        "classDescription": "class contained all basic information/functinality of a failed unlock exterior error"
    }