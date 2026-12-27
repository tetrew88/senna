"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.networkServerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerSerializationError
    target = NetworkServerTarget()
    mothers = (ClassSerializationError, NetworkServerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationError",
        "event": "network server serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server serialization error",
        "classDescription": "class contained all basic information/functinality of all network server serialization error of the core"
    }
