"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientDiffChecked
    target = ServerClientTarget()
