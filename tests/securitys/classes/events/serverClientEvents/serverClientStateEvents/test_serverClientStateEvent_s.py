"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientStateEvent
    target = ServerClientTarget()
