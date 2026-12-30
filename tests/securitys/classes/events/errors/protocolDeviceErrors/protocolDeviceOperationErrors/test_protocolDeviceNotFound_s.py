"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceNotFound
    target = ProtocolDeviceTarget()