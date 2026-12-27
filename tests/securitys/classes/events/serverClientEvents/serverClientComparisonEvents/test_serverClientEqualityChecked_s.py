"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientEqualityChecked
    target = ServerClientTarget()
