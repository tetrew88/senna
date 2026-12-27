"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedCheckFolderExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderExistence
    target = FolderTarget()
