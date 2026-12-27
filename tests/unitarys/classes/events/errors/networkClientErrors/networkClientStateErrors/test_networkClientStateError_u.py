"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStateError
    target = NetworkClientTarget()
    mothers = (ClassStateError, NetworkClientError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkClientStateError",
        "event": "network client state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client state error",
        "classDescription": "class contained all basic information/functinality of all network client state error of the core"
    }
