"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedProcessNetworkServerMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedProcessNetworkServerMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedProcessNetworkServerMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedProcessNetworkServerMessage
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationError,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "process",
        "eventType": "networkServerOperationError",
        "event": "failed process network server message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed process network server message error",
        "classDescription": "class contained all basic information/functinality of a failed process network server message error"
    }
