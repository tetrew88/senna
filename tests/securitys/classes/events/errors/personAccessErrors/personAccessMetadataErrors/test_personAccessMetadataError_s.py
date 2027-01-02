"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.personAccessMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessMetadataError
    target = PersonAccessTarget()
