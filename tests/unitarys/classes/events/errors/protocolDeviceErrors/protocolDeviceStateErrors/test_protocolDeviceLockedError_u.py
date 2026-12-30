"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceLockedError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of protocol device locked error",
        "classDescription": "class contained all basic information/functinality of a protocol device locked error"
    }