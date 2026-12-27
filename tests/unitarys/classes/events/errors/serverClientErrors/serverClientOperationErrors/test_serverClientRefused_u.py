"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientRefused
    target = ServerClientTarget()
    mothers = (ServerClientOperationError,)
    defaultValues = {
        "serverClientAction": "connect",
        "eventType": "serverClientOperationError",
        "event": "server client refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of server client refused error",
        "classDescription": "class contained all basic information/functinality of a server client refused error"
    }
