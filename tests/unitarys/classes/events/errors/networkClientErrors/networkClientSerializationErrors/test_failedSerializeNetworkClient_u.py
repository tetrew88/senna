"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedSerializeNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationError",
        "event": "failed serialize network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize network client error",
        "classDescription": "class contained all basic information/functinality of a failed serialize network client error"
    }
