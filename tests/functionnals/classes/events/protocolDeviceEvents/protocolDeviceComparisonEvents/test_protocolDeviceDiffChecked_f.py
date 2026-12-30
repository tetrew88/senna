"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceDiffChecked
    target = ProtocolDeviceTarget()