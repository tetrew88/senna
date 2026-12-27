"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.invalidFolderChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidFolderChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidFolderChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidFolderChecksum
    target = FolderTarget()
