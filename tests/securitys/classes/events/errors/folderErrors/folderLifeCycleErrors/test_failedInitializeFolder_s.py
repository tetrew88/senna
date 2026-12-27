"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedInitializeFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeFolder
    target = FolderTarget()
