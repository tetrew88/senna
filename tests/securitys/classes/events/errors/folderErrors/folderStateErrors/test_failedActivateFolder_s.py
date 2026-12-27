"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedActivateFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateFolder
    target = FolderTarget()
