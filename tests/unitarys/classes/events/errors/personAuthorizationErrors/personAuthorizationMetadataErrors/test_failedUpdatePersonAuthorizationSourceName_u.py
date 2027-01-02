"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationSourceName
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "personAuthorizationMetadataError",
        "event": "failed update person authorization source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization source name error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization source name error"
    }
