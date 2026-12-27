"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedDeserializeHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHost
    target = HostTarget()
    mothers = (HostSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationError",
        "event": "failed deserialize host",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize host error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize host error"
    }
