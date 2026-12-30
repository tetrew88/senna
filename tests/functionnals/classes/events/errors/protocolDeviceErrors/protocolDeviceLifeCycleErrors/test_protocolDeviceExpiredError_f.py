"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceExpiredError
    target = ProtocolDeviceTarget()