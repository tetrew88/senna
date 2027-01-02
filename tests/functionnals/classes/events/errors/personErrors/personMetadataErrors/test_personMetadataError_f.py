"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.personMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonMetadataError
    target = PersonTarget()
