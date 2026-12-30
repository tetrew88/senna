"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedInitializeProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed initialize protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed initialize protocol device error"
    }