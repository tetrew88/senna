"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedUpdateExteriorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorTags
    target = ExteriorTarget()