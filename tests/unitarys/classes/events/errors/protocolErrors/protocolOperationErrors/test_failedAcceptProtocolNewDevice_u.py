"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedAcceptProtocolNewDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAcceptProtocolNewDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAcceptProtocolNewDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAcceptProtocolNewDevice
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "acceptNewDevice",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed accept protocol new device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed accept protocol new device error",
        "classDescription": "class contained all basic information/functinality of a failed accept protocol new device error"
    }