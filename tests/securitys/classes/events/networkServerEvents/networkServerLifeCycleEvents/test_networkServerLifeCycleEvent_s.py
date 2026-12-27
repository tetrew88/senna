"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerLifeCycleEvent
    target = NetworkServerTarget()
