"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorCloned
    target = ExteriorTarget()