"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorExpired
    target = ExteriorTarget()