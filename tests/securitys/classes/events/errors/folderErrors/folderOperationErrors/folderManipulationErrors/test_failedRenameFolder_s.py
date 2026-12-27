"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedRenameFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameFolder
    target = FolderTarget()
