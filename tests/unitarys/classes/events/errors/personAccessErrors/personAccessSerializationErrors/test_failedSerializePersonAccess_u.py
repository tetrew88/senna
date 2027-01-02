"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.failedSerializePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationError",
        "event": "failed serialize person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize person access error",
        "classDescription": "class contained all basic information/functinality of a failed serialize person access error"
    }
