"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceError
    target = ProtocolDeviceTarget()