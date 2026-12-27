"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedDeserializeExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeExternalHost
    target = ExternalHostTarget()
    mothers = (FailedDeserializeHost, ExternalHostSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationError",
        "event": "failed deserialize external host",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize external host error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize external host error"
    }
