"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStateError
    target = NetworkServerTarget()
    mothers = (ClassStateError, NetworkServerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkServerStateError",
        "event": "network server state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server state error",
        "classDescription": "class contained all basic information/functinality of all network server state error of the core"
    }
