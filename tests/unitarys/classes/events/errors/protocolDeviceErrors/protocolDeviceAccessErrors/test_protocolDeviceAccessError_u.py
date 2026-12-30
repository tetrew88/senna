"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceAccessError
    target = ProtocolDeviceTarget()
    mothers = (ClassAccessError, ProtocolDeviceError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolDeviceAccessError",
        "event": "protocol device access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol device access error",
        "classDescription": "class contained all basic information/functinality of all protocol device access error of the core"
    }