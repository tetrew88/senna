"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientUnlocked
    target = ServerClientTarget()
