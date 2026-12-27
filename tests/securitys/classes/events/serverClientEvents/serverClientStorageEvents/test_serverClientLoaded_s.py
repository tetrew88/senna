"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStorageEvents.serverClientLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientLoaded
    target = ServerClientTarget()
