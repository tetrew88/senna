"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFolderEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFolderEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFolderEquality
    target = FolderTarget()
