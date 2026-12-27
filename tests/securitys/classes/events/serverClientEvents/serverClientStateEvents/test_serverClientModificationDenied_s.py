"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientModificationDenied
    target = ServerClientTarget()
