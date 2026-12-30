"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedCheckPlaceConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPlaceConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPlaceConformity
    target = PlaceTarget()
    mothers = (PlaceStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateError",
        "event": "failed check place conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check place conformity error"
    }