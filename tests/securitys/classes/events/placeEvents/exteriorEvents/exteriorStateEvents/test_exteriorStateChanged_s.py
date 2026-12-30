"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorStateChanged
    target = ExteriorTarget()