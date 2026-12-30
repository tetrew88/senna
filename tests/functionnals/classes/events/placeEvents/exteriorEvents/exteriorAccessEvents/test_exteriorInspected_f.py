"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorInspected
    target = ExteriorTarget()