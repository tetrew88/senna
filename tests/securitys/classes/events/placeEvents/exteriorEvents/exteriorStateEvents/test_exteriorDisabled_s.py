"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorDisabled
    target = ExteriorTarget()