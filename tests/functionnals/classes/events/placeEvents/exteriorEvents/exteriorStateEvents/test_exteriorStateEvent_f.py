"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorStateEvent
    target = ExteriorTarget()