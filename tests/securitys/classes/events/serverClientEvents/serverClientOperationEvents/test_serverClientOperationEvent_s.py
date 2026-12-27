"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientOperationEvent
    target = ServerClientTarget()
