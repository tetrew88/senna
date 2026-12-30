"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceAccessDenied
    target = ProtocolDeviceTarget()