"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDiffChecked
    target = ProtocolTarget()