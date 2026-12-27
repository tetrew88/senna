"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientDiffChecked
    target = ServerClientTarget()
