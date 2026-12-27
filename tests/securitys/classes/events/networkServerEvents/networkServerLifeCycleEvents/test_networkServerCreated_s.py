"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerCreated
    target = NetworkServerTarget()
