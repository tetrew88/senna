"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientEqualityChecked
    target = ServerClientTarget()
