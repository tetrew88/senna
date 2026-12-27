"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientConformityChecked
    target = ServerClientTarget()
