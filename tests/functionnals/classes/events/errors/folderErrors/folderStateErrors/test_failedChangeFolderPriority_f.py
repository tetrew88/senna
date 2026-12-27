"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeFolderPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeFolderPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeFolderPriority
    target = FolderTarget()
