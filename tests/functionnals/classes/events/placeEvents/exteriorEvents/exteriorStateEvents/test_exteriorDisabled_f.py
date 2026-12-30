"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorDisabled
    target = ExteriorTarget()