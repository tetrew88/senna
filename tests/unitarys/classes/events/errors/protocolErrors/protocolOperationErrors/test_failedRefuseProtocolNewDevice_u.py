"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedRefuseProtocolNewDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefuseProtocolNewDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefuseProtocolNewDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefuseProtocolNewDevice
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "refuseNewDevice",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed refuse protocol new device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refuse protocol new device error",
        "classDescription": "class contained all basic information/functinality of a failed refuse protocol new device error"
    }