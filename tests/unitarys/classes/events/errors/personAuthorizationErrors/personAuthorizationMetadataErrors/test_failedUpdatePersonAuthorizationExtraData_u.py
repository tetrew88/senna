"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationExtraData
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "personAuthorizationMetadataError",
        "event": "failed update person authorization extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization extra data error"
    }
