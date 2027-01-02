"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedDeserializePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationError",
        "event": "failed deserialize person authorization",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize person authorization error"
    }
