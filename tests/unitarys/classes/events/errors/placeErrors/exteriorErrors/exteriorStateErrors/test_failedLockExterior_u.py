"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedLockExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockExterior
    target = ExteriorTarget()
    mothers = (FailedLockPlace, ExteriorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateError",
        "event": "failed lock exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock exterior error",
        "classDescription": "class contained all basic information/functinality of a failed lock exterior error"
    }