"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorConformityChecked
    target = ExteriorTarget()