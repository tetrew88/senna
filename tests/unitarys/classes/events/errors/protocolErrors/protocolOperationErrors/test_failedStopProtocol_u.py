"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProtocol
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "stop",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed stop protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop protocol error",
        "classDescription": "class contained all basic information/functinality of a failed stop protocol error"
    }