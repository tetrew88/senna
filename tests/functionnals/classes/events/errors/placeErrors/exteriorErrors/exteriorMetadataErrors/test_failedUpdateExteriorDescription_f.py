"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorDescription
    target = ExteriorTarget()