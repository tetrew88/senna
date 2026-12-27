"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedDeserializeServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeServerClient
    target = ServerClientTarget()
    mothers = (ServerClientSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationError",
        "event": "failed deserialize server client",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize server client error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize server client error"
    }
