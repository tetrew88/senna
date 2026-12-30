"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceLifeCycleError
    target = ProtocolDeviceTarget()
    mothers = (ClassLifeCycleError, ProtocolDeviceError)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "protocol device life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol device life cycle error",
        "classDescription": "class contained all basic information/functinality of all protocol device life cycle error of the core"
    }