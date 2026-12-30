"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceUnlinked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceUnlinked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceUnlinked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceUnlinked
    target = ProtocolDeviceTarget()