"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceExpiredError
    target = ProtocolDeviceTarget()