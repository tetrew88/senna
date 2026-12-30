"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTagRemoved
    target = ExteriorTarget()