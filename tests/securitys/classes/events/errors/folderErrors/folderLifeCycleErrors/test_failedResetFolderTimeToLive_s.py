"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedResetFolderTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetFolderTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetFolderTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetFolderTimeToLive
    target = FolderTarget()
