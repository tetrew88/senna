"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.personMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonMetadataError
    target = PersonTarget()
