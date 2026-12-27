"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientInitialized
    target = ServerClientTarget()
