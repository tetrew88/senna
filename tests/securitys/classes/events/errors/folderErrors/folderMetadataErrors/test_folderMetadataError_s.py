"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.folderMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderMetadataError
    target = FolderTarget()
