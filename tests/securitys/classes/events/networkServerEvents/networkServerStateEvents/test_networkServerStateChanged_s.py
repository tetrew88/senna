"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStateChanged
    target = NetworkServerTarget()
