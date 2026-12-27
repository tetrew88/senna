"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFolder
    target = FolderTarget()
