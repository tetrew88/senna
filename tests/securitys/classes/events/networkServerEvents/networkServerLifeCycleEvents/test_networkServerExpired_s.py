"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerExpired
    target = NetworkServerTarget()
