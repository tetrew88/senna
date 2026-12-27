"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientExpired
    target = ServerClientTarget()
