"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedDeleteFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteFolder
    target = FolderTarget()
