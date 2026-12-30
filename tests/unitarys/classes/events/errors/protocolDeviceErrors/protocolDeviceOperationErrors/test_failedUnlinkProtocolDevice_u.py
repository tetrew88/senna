"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedUnlinkProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlinkProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlinkProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlinkProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationError,)
    defaultValues = {
        "protocolDeviceAction": "unlink",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationError",
        "event": "failed unlink protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlink protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed unlink protocol device error"
    }