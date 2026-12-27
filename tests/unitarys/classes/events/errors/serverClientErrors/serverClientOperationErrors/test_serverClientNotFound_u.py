"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientNotFound
    target = ServerClientTarget()
    mothers = (ServerClientOperationError,)
    defaultValues = {
        "serverClientAction": "search",
        "eventType": "serverClientOperationError",
        "event": "server client not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of server client not found error",
        "classDescription": "class contained all basic information/functinality of a server client not found error"
    }
