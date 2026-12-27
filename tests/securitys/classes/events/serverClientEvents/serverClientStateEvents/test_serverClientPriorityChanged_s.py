"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientPriorityChanged
    target = ServerClientTarget()
