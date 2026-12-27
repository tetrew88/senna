"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderSubfolderCount import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderSubfolderCount_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderSubfolderCount

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderSubfolderCount
    target = FolderTarget()
