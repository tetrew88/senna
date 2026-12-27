"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientCloned
    target = ServerClientTarget()
