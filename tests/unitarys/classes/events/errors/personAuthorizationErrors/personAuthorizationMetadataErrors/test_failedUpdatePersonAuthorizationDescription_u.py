"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationDescription
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "personAuthorizationMetadataError",
        "event": "failed update person authorization description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization description error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization description error"
    }
