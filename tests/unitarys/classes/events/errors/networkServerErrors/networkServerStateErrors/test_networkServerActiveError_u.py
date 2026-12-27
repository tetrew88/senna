"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerActiveError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateError",
        "event": "network server active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of network server active error",
        "classDescription": "class contained all basic information/functinality of a network server active error"
    }
