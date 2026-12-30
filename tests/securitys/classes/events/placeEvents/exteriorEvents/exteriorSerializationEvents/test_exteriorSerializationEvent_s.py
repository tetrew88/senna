"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorSerializationEvent
    target = ExteriorTarget()