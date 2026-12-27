"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientRegistered
    target = ServerClientTarget()
