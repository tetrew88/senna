"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.exteriorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorMetadataError
    target = ExteriorTarget()