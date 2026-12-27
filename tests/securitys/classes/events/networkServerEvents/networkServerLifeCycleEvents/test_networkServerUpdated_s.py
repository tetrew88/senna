"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerUpdated
    target = NetworkServerTarget()
