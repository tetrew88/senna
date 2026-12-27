"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedDeserializeNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationError",
        "event": "failed deserialize network client",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize network client error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize network client error"
    }
