"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedLockFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockFolder
    target = FolderTarget()
