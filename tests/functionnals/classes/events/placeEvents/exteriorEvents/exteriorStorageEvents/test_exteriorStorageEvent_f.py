"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorStorageEvent
    target = ExteriorTarget()