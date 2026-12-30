"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorLoaded
    target = ExteriorTarget()