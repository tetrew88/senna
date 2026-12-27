"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.folderMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderMetadataError
    target = FolderTarget()
