"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientAccessEvent
    target = ServerClientTarget()
