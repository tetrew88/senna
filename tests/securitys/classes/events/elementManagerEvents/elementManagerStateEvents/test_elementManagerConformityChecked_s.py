"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerConformityChecked
    target = ElementManagerTarget()