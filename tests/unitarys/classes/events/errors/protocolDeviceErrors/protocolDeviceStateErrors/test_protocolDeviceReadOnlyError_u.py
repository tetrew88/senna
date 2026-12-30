"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceReadOnlyError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateError",
        "event": "protocol device read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol device read only error",
        "classDescription": "class contained all basic information/functinality of a protocol device read only error"
    }