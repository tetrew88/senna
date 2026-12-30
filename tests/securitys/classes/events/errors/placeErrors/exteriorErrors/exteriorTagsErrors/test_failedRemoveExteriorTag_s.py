"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedRemoveExteriorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveExteriorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveExteriorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveExteriorTag
    target = ExteriorTarget()