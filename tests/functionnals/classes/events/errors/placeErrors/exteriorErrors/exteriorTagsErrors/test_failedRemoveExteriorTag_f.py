"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedRemoveExteriorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveExteriorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveExteriorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveExteriorTag
    target = ExteriorTarget()