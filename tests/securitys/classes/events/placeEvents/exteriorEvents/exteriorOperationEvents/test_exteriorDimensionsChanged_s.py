"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorDimensionsChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorDimensionsChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorDimensionsChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorDimensionsChanged
    target = ExteriorTarget()