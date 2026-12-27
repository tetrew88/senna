"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientUnlocked
    target = ServerClientTarget()
