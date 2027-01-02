"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedSerializePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationError",
        "event": "failed serialize person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed serialize person authorization error"
    }
