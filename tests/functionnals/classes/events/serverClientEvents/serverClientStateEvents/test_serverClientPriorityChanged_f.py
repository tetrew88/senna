"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientPriorityChanged
    target = ServerClientTarget()
