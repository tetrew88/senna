"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderPermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFolderPermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFolderPermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFolderPermissions
    target = FolderTarget()
