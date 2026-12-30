"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceComparisonEvent
    target = ProtocolDeviceTarget()