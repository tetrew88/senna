"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientDisabled
    target = ServerClientTarget()
