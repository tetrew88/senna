"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientConnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientConnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientConnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientConnected
    target = ServerClientTarget()
