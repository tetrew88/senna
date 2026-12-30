"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTagAdded
    target = ExteriorTarget()