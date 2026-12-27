"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.fileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTagsError
    target = FileTarget()
