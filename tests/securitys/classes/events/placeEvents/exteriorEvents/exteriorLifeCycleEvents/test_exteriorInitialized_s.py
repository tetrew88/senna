"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorInitialized
    target = ExteriorTarget()