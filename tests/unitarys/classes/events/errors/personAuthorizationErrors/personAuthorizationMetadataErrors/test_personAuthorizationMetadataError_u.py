"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.personAuthorizationMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationMetadataError
    target = PersonAuthorizationTarget()
    mothers = (ClassMetadataError, PersonAuthorizationError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personAuthorizationMetadataError",
        "event": "person authorization metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization metadata error",
        "classDescription": "class contained all basic information/functinality of all person authorization metadata error of the core"
    }
