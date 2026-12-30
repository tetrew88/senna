"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedInspectProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolDeviceAccessError",
        "event": "failed inspect protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed inspect protocol device error"
    }