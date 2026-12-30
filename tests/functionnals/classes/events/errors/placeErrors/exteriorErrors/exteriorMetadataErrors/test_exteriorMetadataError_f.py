"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.exteriorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorMetadataError
    target = ExteriorTarget()