"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.exteriorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTagsError
    target = ExteriorTarget()