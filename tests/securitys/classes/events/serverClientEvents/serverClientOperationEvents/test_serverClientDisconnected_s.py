"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientDisconnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientDisconnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientDisconnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientDisconnected
    target = ServerClientTarget()
