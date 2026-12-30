"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorExtraData
    target = ExteriorTarget()