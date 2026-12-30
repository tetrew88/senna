"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDeviceState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolDeviceState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolDeviceState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolDeviceState
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolDeviceStateError",
        "event": "failed change protocol device state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol device state error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol device state error"
    }