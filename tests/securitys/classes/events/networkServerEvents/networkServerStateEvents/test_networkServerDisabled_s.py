"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerDisabled
    target = NetworkServerTarget()
