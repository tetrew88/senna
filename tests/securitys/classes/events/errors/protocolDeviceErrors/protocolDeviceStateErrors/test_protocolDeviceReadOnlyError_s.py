"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceReadOnlyError
    target = ProtocolDeviceTarget()