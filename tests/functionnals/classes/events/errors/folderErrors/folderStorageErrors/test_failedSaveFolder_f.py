"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedSaveFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveFolder
    target = FolderTarget()
