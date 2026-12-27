"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerInspected
    target = NetworkServerTarget()
