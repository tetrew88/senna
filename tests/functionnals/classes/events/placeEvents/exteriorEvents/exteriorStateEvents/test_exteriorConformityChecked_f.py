"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorConformityChecked
    target = ExteriorTarget()