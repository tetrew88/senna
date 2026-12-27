"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.networkClientSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientSerializationError
    target = NetworkClientTarget()
    mothers = (ClassSerializationError, NetworkClientError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationError",
        "event": "network client serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client serialization error",
        "classDescription": "class contained all basic information/functinality of all network client serialization error of the core"
    }
