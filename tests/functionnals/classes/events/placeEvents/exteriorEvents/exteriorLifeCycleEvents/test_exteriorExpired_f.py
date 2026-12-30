"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorExpired
    target = ExteriorTarget()