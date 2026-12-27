"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientEvent
    target = ServerClientTarget()
