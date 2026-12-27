"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientStateChanged
    target = ServerClientTarget()
