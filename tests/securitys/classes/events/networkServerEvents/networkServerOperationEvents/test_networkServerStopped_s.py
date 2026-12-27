"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStopped
    target = NetworkServerTarget()
