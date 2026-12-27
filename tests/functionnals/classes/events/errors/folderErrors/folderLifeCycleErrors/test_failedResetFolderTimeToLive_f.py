"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedResetFolderTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetFolderTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetFolderTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetFolderTimeToLive
    target = FolderTarget()
