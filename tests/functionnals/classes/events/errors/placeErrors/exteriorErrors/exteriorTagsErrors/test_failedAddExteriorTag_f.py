"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedAddExteriorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddExteriorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddExteriorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddExteriorTag
    target = ExteriorTarget()