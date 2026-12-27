"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientUnregistered
    target = ServerClientTarget()
