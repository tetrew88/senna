"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorSourceName
    target = ExteriorTarget()