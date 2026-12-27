"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientEvent
    target = ServerClientTarget()
