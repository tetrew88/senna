"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorRegistered
    target = ExteriorTarget()