"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCreateFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateFolder
    target = FolderTarget()
