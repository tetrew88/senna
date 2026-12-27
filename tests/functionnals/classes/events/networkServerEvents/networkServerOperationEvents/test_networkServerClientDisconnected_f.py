"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerClientDisconnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerClientDisconnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerClientDisconnected
    target = NetworkServerTarget()
