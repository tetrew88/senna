"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorCloned
    target = ExteriorTarget()