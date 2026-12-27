"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientError
    target = ServerClientTarget()
    mothers = (ServerClientEvent, ClassError)
    defaultValues = {
        "eventType": "serverClientError",
        "event": "server client error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client error",
        "classDescription": "class contained all basic information/functinality of all server client error of the core"
    }
