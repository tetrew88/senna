"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerClientDisconnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerClientDisconnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerClientDisconnected
    target = NetworkServerTarget()
