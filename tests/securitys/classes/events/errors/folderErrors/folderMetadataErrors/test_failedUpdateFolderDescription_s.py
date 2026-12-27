"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderDescription
    target = FolderTarget()
