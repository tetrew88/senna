"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorPriorityChanged
    target = ExteriorTarget()