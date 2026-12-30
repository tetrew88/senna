"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorStateChanged
    target = ExteriorTarget()