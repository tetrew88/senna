"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.personPreferenceSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceSerializationError
    target = PersonPreferenceTarget()
    mothers = (ClassSerializationError, PersonPreferenceError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationError",
        "event": "person preference serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference serialization error",
        "classDescription": "class contained all basic information/functinality of all person preference serialization error of the core"
    }
