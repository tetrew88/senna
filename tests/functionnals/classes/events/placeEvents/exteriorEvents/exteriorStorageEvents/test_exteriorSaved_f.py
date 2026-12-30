"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorSaved
    target = ExteriorTarget()