"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.serverClientSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientSerializationError
    target = ServerClientTarget()
    mothers = (ClassSerializationError, ServerClientError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationError",
        "event": "server client serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client serialization error",
        "classDescription": "class contained all basic information/functinality of all server client serialization error of the core"
    }
