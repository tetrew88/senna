"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeFolderState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeFolderState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeFolderState
    target = FolderTarget()
