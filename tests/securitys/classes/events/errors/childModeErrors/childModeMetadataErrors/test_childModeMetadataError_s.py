"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.childModeMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeMetadataError
    target = ChildModeTarget()
