"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorDimensions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExteriorDimensions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExteriorDimensions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExteriorDimensions
    target = ExteriorTarget()
    mothers = (FailedChangePlaceDimensions, ExteriorOperationError)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "failed change exterior dimensions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change exterior dimensions error",
        "classDescription": "class contained all basic information/functinality of a failed change exterior dimensions error"
    }