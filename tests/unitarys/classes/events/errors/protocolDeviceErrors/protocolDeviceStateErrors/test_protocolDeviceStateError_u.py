"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceStateError
    target = ProtocolDeviceTarget()
    mothers = (ClassStateError, ProtocolDeviceError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device state error",
        "classDescription": "class contained all basic information/functinality of all protocol device state error of the core"
    }