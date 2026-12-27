"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientDisconnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientDisconnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientDisconnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientDisconnected
    target = ServerClientTarget()
