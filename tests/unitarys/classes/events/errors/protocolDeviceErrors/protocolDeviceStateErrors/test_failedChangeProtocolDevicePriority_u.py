"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDevicePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolDevicePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolDevicePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolDevicePriority
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolDeviceStateError",
        "event": "failed change protocol device priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol device priority error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol device priority error"
    }