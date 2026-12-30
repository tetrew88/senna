"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorEvent
    target = ExteriorTarget()