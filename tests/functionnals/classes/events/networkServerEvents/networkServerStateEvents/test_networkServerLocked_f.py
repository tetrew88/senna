"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerLocked
    target = NetworkServerTarget()
