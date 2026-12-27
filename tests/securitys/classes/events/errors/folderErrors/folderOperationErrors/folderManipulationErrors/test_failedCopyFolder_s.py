"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCopyFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyFolder
    target = FolderTarget()
