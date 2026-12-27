"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.externalHostSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSerializationError
    target = ExternalHostTarget()
    mothers = (HostSerializationError, ExternalHostError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationError",
        "event": "external host serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host serialization error",
        "classDescription": "class contained all basic information/functinality of all external host serialization error of the core"
    }
