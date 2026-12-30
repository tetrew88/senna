"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorDimensionsChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorDimensionsChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorDimensionsChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorDimensionsChanged
    target = ExteriorTarget()