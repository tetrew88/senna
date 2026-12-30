"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceNotFound
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationError,)
    defaultValues = {
        "protocolDeviceAction": "search",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationError",
        "event": "protocol device not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of protocol device not found error",
        "classDescription": "class contained all basic information/functinality of a protocol device not found error"
    }