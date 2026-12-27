"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedSerializeSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSennaHost
    target = SennaHostTarget()
    mothers = (FailedSerializeHost, SennaHostSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationError",
        "event": "failed serialize senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize senna host error",
        "classDescription": "class contained all basic information/functinality of a failed serialize senna host error"
    }
