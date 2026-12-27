"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientCloned
    target = ServerClientTarget()
