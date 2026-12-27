"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderPath
    target = FolderTarget()
