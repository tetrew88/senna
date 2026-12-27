"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientInitialized
    target = ServerClientTarget()
