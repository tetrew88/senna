"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientLocked
    target = ServerClientTarget()
