"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorInitialized
    target = ExteriorTarget()