"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStarted
    target = NetworkServerTarget()
