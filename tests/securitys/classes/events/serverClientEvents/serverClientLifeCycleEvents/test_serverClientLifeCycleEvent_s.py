"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientLifeCycleEvent
    target = ServerClientTarget()
