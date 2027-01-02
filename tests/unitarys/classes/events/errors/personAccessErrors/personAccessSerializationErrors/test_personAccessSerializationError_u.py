"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.personAccessSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessSerializationError
    target = PersonAccessTarget()
    mothers = (ClassSerializationError, PersonAccessError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationError",
        "event": "person access serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access serialization error",
        "classDescription": "class contained all basic information/functinality of all person access serialization error of the core"
    }
