"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedMoveFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveFolder
    target = FolderTarget()
