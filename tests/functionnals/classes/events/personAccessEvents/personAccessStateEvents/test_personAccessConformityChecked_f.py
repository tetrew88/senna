"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessConformityChecked
    target = PersonAccessTarget()
