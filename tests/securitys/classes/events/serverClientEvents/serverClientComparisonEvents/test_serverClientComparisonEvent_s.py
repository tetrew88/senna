"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientComparisonEvent
    target = ServerClientTarget()
