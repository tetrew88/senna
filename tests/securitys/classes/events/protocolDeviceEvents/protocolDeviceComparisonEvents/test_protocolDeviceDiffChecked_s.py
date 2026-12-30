"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceDiffChecked
    target = ProtocolDeviceTarget()