"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientStateChanged
    target = ServerClientTarget()
