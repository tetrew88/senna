"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTagsUpdated
    target = ExteriorTarget()