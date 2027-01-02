"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedDeserializePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationError",
        "event": "failed deserialize person preference",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize person preference error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize person preference error"
    }
