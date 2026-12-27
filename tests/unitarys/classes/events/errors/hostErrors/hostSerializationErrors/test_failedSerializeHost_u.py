"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedSerializeHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHost
    target = HostTarget()
    mothers = (HostSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationError",
        "event": "failed serialize host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize host error",
        "classDescription": "class contained all basic information/functinality of a failed serialize host error"
    }
