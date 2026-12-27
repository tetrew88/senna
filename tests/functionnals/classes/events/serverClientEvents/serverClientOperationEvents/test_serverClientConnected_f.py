"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientConnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientConnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientConnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientConnected
    target = ServerClientTarget()
