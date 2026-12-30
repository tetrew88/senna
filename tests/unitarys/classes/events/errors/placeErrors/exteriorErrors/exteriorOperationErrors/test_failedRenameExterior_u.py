"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedRenameExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameExterior
    target = ExteriorTarget()
    mothers = (FailedRenamePlace, ExteriorOperationError)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "failed rename exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename exterior error",
        "classDescription": "class contained all basic information/functinality of a failed rename exterior error"
    }