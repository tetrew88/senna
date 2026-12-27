"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerClientConnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerClientConnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerClientConnected
    target = NetworkServerTarget()
