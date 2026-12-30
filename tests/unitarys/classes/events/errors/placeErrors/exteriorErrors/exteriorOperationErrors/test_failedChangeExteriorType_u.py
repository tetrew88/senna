"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorType import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExteriorType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExteriorType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExteriorType
    target = ExteriorTarget()
    mothers = (FailedChangePlaceType, ExteriorOperationError)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "failed change exterior type",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change exterior type error",
        "classDescription": "class contained all basic information/functinality of a failed change exterior type error"
    }