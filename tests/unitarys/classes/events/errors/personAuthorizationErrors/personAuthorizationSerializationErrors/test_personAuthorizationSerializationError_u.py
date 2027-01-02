"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.personAuthorizationSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationSerializationError
    target = PersonAuthorizationTarget()
    mothers = (ClassSerializationError, PersonAuthorizationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationError",
        "event": "person authorization serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization serialization error",
        "classDescription": "class contained all basic information/functinality of all person authorization serialization error of the core"
    }
