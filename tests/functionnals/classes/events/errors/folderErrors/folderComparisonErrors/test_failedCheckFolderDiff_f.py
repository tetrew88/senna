"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFolderDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFolderDiff
    target = FolderTarget()
