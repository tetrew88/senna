"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerConformityChecked
    target = NetworkServerTarget()
