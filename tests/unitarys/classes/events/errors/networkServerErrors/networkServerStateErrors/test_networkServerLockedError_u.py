"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerLockedError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateError",
        "event": "network server locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of network server locked error",
        "classDescription": "class contained all basic information/functinality of a network server locked error"
    }
