"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTagsUpdated
    target = ExteriorTarget()