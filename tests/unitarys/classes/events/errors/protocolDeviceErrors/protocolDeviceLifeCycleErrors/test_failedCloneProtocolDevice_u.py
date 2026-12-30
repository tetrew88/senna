"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCloneProtocolDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProtocolDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProtocolDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProtocolDevice
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed clone protocol device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone protocol device error",
        "classDescription": "class contained all basic information/functinality of a failed clone protocol device error"
    }