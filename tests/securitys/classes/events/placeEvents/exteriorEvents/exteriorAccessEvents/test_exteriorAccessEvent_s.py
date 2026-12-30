"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorAccessEvent
    target = ExteriorTarget()