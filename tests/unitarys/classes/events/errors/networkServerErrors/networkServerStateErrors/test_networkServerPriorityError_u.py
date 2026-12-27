"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerPriorityError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "networkServerStateError",
        "event": "network server priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network server priority error",
        "classDescription": "class contained all basic information/functinality of a network server priority error"
    }
