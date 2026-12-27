"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerOperationError
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationEvent, NetworkServerError)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "",
        "eventType": "networkServerOperationError",
        "event": "network server operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server operation error",
        "classDescription": "class contained all basic information/functinality of all network server operation error of the core"
    }
