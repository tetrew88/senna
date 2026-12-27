"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.failedSerializeNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationError",
        "event": "failed serialize network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize network server error",
        "classDescription": "class contained all basic information/functinality of a failed serialize network server error"
    }
