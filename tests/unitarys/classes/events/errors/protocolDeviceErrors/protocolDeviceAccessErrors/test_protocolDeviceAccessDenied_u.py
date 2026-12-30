"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceAccessDenied
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolDeviceAccessError",
        "event": "protocol device access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of protocol device access denied error",
        "classDescription": "class contained all basic information/functinality of a protocol device access denied error"
    }