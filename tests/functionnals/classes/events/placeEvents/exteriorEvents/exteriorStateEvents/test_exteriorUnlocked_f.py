"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorUnlocked
    target = ExteriorTarget()