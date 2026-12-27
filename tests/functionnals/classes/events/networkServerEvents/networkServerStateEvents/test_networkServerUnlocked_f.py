"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerUnlocked
    target = NetworkServerTarget()
