"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedDisableProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateError",
        "event": "failed disable protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed disable protocol device error"
    }