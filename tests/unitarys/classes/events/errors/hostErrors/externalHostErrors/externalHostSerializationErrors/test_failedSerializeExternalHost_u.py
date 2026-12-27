"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedSerializeExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeExternalHost
    target = ExternalHostTarget()
    mothers = (FailedSerializeHost, ExternalHostSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationError",
        "event": "failed serialize external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize external host error",
        "classDescription": "class contained all basic information/functinality of a failed serialize external host error"
    }
