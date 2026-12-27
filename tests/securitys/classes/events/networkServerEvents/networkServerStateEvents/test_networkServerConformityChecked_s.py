"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerConformityChecked
    target = NetworkServerTarget()
