"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.personSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonSerializationError
    target = PersonTarget()
    mothers = (ClassSerializationError, PersonError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationError",
        "event": "person serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person serialization error",
        "classDescription": "class contained all basic information/functinality of all person serialization error of the core"
    }
