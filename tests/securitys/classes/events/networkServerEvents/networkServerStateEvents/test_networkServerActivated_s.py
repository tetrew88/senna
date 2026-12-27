"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerActivated
    target = NetworkServerTarget()
