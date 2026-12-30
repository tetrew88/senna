"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDevicePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDevicePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDevicePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDevicePriorityError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol device priority error",
        "classDescription": "class contained all basic information/functinality of a protocol device priority error"
    }