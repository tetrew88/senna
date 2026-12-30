"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedCheckExteriorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExteriorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExteriorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExteriorConformity
    target = ExteriorTarget()
    mothers = (FailedCheckPlaceConformity, ExteriorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateError",
        "event": "failed check exterior conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check exterior conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check exterior conformity error"
    }