"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientUpdated
    target = ServerClientTarget()
