"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed update protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device error"
    }