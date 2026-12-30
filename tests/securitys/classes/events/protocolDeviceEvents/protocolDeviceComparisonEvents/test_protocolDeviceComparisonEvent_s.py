"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceComparisonEvent
    target = ProtocolDeviceTarget()