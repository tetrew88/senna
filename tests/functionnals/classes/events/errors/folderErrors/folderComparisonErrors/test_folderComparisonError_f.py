"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.folderComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderComparisonError
    target = FolderTarget()
