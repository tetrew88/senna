"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolderTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolderTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolderTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolderTimeToLive
    target = FolderTarget()
