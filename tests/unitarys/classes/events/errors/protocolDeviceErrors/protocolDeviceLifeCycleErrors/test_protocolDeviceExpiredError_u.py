"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceExpiredError
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "protocol device expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of protocol device expired error",
        "classDescription": "class contained all basic information/functinality of a protocol device expired error"
    }