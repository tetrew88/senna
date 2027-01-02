"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.personAccessMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessMetadataError
    target = PersonAccessTarget()
