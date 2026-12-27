"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientStorageEvent
    target = ServerClientTarget()
