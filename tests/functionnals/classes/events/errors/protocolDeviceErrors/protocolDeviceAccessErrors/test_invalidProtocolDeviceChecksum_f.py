"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.invalidProtocolDeviceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProtocolDeviceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProtocolDeviceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProtocolDeviceChecksum
    target = ProtocolDeviceTarget()