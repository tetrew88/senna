"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorLifeCycleEvent
    target = ExteriorTarget()