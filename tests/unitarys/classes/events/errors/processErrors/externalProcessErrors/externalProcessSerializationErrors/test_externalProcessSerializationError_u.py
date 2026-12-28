"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.externalProcessSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSerializationError
    target = ExternalProcessTarget()
    mothers = (ProcessSerializationError, ExternalProcessError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationError",
        "event": "external process serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process serialization error",
        "classDescription": "class contained all basic information/functinality of all external process serialization error of the core"
    }
