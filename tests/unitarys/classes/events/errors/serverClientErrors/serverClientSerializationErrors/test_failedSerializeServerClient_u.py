"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientSerializationErrors.failedSerializeServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeServerClient
    target = ServerClientTarget()
    mothers = (ServerClientSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationError",
        "event": "failed serialize server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize server client error",
        "classDescription": "class contained all basic information/functinality of a failed serialize server client error"
    }
