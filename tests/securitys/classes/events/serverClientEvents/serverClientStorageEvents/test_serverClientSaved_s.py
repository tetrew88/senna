"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientSaved
    target = ServerClientTarget()
