"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorFiles import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExteriorFiles_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExteriorFiles

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExteriorFiles
    target = ExteriorTarget()
    mothers = (FailedChangePlaceFiles, ExteriorOperationError)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "failed change exterior files",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change exterior files error",
        "classDescription": "class contained all basic information/functinality of a failed change exterior files error"
    }