"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolEqualityChecked
    target = ProtocolTarget()