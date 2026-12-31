"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolEqualityChecked
    target = ProtocolTarget()