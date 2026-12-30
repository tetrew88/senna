"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorEvent
    target = ExteriorTarget()