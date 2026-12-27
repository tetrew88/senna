"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemConformityChecked
    target = SystemTarget()
