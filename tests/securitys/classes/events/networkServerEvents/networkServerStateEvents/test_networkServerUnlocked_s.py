"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerUnlocked
    target = NetworkServerTarget()
