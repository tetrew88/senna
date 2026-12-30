"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorLoaded
    target = ExteriorTarget()