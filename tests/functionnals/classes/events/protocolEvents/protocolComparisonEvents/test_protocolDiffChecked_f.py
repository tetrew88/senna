"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDiffChecked
    target = ProtocolTarget()