"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceLinked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceLinked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceLinked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceLinked
    target = ProtocolDeviceTarget()