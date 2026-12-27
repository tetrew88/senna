"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerClientConnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerClientConnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerClientConnected
    target = NetworkServerTarget()
