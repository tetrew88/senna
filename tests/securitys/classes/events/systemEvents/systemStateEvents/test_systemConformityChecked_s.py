"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemConformityChecked
    target = SystemTarget()
