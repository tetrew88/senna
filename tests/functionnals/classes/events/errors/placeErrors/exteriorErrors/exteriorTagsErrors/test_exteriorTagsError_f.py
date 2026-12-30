"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.exteriorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTagsError
    target = ExteriorTarget()