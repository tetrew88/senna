"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonConformityChecked
    target = PersonTarget()
