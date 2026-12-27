"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerLocked
    target = NetworkServerTarget()
