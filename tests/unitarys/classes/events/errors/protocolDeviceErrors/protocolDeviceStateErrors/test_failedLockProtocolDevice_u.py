"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedLockProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateError",
        "event": "failed lock protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed lock protocol device error"
    }