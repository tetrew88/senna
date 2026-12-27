"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedLoadFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadFolder
    target = FolderTarget()
