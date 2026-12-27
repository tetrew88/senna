"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.fileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileMetadataError
    target = FileTarget()
