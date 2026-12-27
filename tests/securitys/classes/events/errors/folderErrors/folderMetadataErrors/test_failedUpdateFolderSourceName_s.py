"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderSourceName
    target = FolderTarget()
