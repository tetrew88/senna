"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedCheckFolderConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFolderConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFolderConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFolderConformity
    target = FolderTarget()
