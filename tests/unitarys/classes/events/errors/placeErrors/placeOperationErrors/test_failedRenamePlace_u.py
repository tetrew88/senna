"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedRenamePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenamePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenamePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenamePlace
    target = PlaceTarget()
    mothers = (PlaceOperationError,)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationError",
        "event": "failed rename place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename place error",
        "classDescription": "class contained all basic information/functinality of a failed rename place error"
    }