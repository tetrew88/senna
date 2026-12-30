"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.domicileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSerializationError
    target = DomicileTarget()
    mothers = (ClassSerializationError, DomicileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationError",
        "event": "domicile serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile serialization error",
        "classDescription": "class contained all basic information/functinality of all domicile serialization error of the core"
    }