"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedCheckFolderChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFolderChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFolderChecksum
    target = FolderTarget()
