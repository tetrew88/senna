"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedAnalyzeFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeFolder
    target = FolderTarget()
