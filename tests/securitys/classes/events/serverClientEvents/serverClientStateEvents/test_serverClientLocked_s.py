"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientLocked
    target = ServerClientTarget()
