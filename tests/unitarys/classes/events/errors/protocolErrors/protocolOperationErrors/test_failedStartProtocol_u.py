"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProtocol
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "start",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed start protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start protocol error",
        "classDescription": "class contained all basic information/functinality of a failed start protocol error"
    }