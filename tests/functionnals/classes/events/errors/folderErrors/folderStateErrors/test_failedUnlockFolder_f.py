"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedUnlockFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockFolder
    target = FolderTarget()
