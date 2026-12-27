"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerInitialized
    target = NetworkServerTarget()
