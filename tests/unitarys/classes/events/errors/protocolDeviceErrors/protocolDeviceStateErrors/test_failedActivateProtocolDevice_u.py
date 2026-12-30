"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedActivateProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateError",
        "event": "failed activate protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed activate protocol device error"
    }