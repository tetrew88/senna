"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderSize
    target = FolderTarget()
