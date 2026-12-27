"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientOperationError
    target = ServerClientTarget()
    mothers = (ServerClientOperationEvent, ServerClientError)
    defaultValues = {
        "serverClientAction": "",
        "eventType": "serverClientOperationError",
        "event": "server client operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client operation error",
        "classDescription": "class contained all basic information/functinality of all server client operation error of the core"
    }
