"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorLocked
    target = ExteriorTarget()