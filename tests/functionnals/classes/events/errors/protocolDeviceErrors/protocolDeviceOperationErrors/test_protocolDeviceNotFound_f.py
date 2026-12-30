"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceNotFound
    target = ProtocolDeviceTarget()