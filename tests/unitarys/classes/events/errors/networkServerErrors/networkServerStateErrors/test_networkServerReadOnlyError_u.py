"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerReadOnlyError
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateError",
        "event": "network server read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network server read only error",
        "classDescription": "class contained all basic information/functinality of a network server read only error"
    }
