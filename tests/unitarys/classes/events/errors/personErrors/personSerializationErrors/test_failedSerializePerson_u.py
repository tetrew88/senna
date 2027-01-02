"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.failedSerializePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePerson
    target = PersonTarget()
    mothers = (PersonSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationError",
        "event": "failed serialize person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize person error",
        "classDescription": "class contained all basic information/functinality of a failed serialize person error"
    }
