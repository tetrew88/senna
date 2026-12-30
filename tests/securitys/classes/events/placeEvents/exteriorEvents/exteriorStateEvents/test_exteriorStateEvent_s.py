"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorStateEvent
    target = ExteriorTarget()