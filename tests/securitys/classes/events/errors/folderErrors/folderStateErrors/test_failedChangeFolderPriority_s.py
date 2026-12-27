"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeFolderPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeFolderPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeFolderPriority
    target = FolderTarget()
