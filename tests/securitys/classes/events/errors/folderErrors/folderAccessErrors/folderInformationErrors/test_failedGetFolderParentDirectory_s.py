"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderParentDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderParentDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderParentDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderParentDirectory
    target = FolderTarget()
