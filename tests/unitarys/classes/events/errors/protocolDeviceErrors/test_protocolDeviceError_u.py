"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceEvent, ClassError)
    defaultValues = {
        "eventType": "protocolDeviceError",
        "event": "protocol device error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device error",
        "classDescription": "class contained all basic information/functinality of all protocol device error of the core"
    }