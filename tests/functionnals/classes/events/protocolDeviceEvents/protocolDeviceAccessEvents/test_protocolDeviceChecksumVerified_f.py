"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceChecksumVerified
    target = ProtocolDeviceTarget()