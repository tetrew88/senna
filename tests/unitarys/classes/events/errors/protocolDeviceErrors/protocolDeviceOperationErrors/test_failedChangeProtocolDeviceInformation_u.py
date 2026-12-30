"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedChangeProtocolDeviceInformation import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolDeviceInformation_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolDeviceInformation

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolDeviceInformation
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationError,)
    defaultValues = {
        "protocolDeviceAction": "changeInformation",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationError",
        "event": "failed change protocol device information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol device information error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol device information error"
    }