"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessConformityChecked
    target = PersonAccessTarget()
