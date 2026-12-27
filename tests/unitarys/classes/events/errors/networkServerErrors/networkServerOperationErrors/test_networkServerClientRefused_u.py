"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerClientRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerClientRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerClientRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerClientRefused
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationError,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "connect",
        "eventType": "networkServerOperationError",
        "event": "network server client refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network server client refused error",
        "classDescription": "class contained all basic information/functinality of a network server client refused error"
    }
