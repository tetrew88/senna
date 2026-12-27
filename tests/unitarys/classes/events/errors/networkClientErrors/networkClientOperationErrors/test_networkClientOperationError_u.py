"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.networkClientOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientOperationError
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationEvent, NetworkClientError)
    defaultValues = {
        "networkClientAction": "",
        "eventType": "networkClientOperationError",
        "event": "network client operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client operation error",
        "classDescription": "class contained all basic information/functinality of all network client operation error of the core"
    }
