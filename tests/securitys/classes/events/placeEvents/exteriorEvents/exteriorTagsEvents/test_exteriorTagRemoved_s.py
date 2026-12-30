"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTagRemoved
    target = ExteriorTarget()