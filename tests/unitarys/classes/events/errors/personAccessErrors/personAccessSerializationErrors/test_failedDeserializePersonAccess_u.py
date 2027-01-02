"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedDeserializePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationError",
        "event": "failed deserialize person access",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize person access error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize person access error"
    }
