"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorDescription
    target = ExteriorTarget()