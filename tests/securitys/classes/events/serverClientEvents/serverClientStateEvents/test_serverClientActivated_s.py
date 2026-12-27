"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientActivated
    target = ServerClientTarget()
