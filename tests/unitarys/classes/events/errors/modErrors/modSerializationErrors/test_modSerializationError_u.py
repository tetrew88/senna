"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.modSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModSerializationError
    target = ModTarget()
    mothers = (ClassSerializationError, ModError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationError",
        "event": "mod serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod serialization error",
        "classDescription": "class contained all basic information/functinality of all mod serialization error of the core"
    }
