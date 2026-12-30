"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorSourceName
    target = ExteriorTarget()