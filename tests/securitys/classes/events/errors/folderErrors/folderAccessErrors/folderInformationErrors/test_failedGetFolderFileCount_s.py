"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderFileCount import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderFileCount_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderFileCount

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderFileCount
    target = FolderTarget()
