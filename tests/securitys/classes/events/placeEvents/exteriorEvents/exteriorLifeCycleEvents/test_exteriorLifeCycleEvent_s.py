"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorLifeCycleEvent
    target = ExteriorTarget()