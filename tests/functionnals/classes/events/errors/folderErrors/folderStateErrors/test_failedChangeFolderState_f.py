"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeFolderState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeFolderState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeFolderState
    target = FolderTarget()
