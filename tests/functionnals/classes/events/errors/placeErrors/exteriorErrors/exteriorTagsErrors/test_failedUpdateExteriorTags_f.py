"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedUpdateExteriorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorTags
    target = ExteriorTarget()