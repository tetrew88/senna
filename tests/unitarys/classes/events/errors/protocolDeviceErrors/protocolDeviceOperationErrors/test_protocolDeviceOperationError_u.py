"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceOperationError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationEvent, ProtocolDeviceError)
    defaultValues = {
        "protocolDeviceAction": "",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationError",
        "event": "protocol device operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device operation error",
        "classDescription": "class contained all basic information/functinality of all protocol device operation error of the core"
    }