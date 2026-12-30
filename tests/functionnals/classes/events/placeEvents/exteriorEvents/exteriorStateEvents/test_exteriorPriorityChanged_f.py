"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorPriorityChanged
    target = ExteriorTarget()