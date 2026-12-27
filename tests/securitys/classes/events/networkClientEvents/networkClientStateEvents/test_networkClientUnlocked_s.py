"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientUnlocked
    target = NetworkClientTarget()
