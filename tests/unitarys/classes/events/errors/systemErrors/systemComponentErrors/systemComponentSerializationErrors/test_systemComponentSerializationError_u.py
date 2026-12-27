"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.systemComponentSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentSerializationError
    target = SystemComponentTarget()
    mothers = (ClassSerializationError, SystemComponentError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationError",
        "event": "system component serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component serialization error",
        "classDescription": "class contained all basic information/functinality of all system component serialization error of the core"
    }
