"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorSerializationEvent
    target = ExteriorTarget()