"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedDeserializeNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationError",
        "event": "failed deserialize network server",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize network server error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize network server error"
    }
