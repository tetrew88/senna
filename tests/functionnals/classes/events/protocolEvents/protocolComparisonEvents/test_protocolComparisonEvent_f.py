"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolComparisonEvents.protocolComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolComparisonEvent
    target = ProtocolTarget()