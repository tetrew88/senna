"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceActiveError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol device active error",
        "classDescription": "class contained all basic information/functinality of a protocol device active error"
    }