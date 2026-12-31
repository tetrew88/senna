"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedReconnectProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReconnectProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReconnectProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReconnectProtocol
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "reconnect",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed reconnect protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reconnect protocol error",
        "classDescription": "class contained all basic information/functinality of a failed reconnect protocol error"
    }