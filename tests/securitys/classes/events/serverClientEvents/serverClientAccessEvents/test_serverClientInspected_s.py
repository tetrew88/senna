"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientInspected
    target = ServerClientTarget()
