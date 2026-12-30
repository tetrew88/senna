"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorStorageEvent
    target = ExteriorTarget()