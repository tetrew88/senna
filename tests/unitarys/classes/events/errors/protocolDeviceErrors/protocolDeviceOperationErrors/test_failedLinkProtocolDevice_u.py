"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedLinkProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLinkProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLinkProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLinkProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationError,)
    defaultValues = {
        "protocolDeviceAction": "link",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationError",
        "event": "failed link protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed link protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed link protocol device error"
    }