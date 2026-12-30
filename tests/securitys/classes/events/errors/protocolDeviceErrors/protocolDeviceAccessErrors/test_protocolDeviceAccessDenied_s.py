"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceAccessDenied
    target = ProtocolDeviceTarget()