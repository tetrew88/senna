"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedDeserializePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePerson
    target = PersonTarget()
    mothers = (PersonSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationError",
        "event": "failed deserialize person",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize person error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize person error"
    }
