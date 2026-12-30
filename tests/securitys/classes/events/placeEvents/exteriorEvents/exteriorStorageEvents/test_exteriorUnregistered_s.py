"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorUnregistered
    target = ExteriorTarget()