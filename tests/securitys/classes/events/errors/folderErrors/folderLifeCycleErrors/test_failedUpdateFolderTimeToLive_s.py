"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolderTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFolderTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFolderTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFolderTimeToLive
    target = FolderTarget()
