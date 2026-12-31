"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerConformityChecked
    target = ElementManagerTarget()