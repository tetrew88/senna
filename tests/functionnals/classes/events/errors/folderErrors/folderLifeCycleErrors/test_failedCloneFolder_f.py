"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCloneFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneFolder
    target = FolderTarget()
