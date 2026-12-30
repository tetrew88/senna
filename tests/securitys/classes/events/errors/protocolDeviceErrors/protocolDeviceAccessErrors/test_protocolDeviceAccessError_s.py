"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceAccessError
    target = ProtocolDeviceTarget()