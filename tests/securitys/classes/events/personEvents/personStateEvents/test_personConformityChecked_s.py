"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonConformityChecked
    target = PersonTarget()
