"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.fileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileMetadataError
    target = FileTarget()
