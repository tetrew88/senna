"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.invalidFolderChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidFolderChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidFolderChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidFolderChecksum
    target = FolderTarget()
