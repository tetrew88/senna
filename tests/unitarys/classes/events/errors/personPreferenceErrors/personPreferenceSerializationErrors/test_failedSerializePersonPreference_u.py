"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedSerializePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationError",
        "event": "failed serialize person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize person preference error",
        "classDescription": "class contained all basic information/functinality of a failed serialize person preference error"
    }
