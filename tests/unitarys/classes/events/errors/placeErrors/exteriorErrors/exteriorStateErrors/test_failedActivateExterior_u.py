"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedActivateExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateExterior
    target = ExteriorTarget()
    mothers = (FailedActivatePlace, ExteriorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateError",
        "event": "failed activate exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate exterior error",
        "classDescription": "class contained all basic information/functinality of a failed activate exterior error"
    }