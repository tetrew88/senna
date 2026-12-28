"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessSerializationErrors.sennaProcessSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSerializationError
    target = SennaProcessTarget()
    mothers = (ProcessSerializationError, SennaProcessError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationError",
        "event": "senna process serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process serialization error",
        "classDescription": "class contained all basic information/functinality of all senna process serialization error of the core"
    }
