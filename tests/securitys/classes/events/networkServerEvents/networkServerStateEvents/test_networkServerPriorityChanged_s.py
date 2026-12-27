"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerPriorityChanged
    target = NetworkServerTarget()
