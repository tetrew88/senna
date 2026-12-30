"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorExtraData
    target = ExteriorTarget()