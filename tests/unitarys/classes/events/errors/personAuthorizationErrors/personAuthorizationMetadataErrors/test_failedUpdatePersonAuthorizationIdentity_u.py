"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationIdentity
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "personAuthorizationMetadataError",
        "event": "failed update person authorization identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization identity error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization identity error"
    }
