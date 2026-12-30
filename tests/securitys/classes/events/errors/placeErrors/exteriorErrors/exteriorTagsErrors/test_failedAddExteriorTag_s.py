"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedAddExteriorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddExteriorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddExteriorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddExteriorTag
    target = ExteriorTarget()