"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientInitialized
    target = NetworkClientTarget()
