"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientExpired
    target = ServerClientTarget()
