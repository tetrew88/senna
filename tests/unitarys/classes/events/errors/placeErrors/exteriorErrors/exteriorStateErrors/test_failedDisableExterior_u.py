"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedDisableExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableExterior
    target = ExteriorTarget()
    mothers = (FailedDisablePlace, ExteriorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateError",
        "event": "failed disable exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable exterior error",
        "classDescription": "class contained all basic information/functinality of a failed disable exterior error"
    }