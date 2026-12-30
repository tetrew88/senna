"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorAccessEvent
    target = ExteriorTarget()