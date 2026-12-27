"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedCheckFolderChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderChecksum
    target = FolderTarget()
