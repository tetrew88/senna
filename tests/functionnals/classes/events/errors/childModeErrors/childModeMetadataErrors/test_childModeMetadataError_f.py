"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.childModeMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeMetadataError
    target = ChildModeTarget()
