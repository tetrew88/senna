"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedUnlockProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateError",
        "event": "failed unlock protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed unlock protocol device error"
    }