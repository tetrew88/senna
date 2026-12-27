"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderLink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderLink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderLink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderLink
    target = FolderTarget()
