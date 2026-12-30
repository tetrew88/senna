"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCreateProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed create protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed create protocol device error"
    }