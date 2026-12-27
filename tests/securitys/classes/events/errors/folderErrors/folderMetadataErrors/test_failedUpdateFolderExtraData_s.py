"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderExtraData
    target = FolderTarget()
