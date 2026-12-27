"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerInitialized
    target = NetworkServerTarget()
