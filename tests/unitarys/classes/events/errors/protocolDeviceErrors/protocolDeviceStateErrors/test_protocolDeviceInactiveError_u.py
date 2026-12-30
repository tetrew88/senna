"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceInactiveError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol device inactive error",
        "classDescription": "class contained all basic information/functinality of a protocol device inactive error"
    }