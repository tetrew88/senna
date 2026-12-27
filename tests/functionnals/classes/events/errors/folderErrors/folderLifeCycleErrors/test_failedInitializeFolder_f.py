"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedInitializeFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeFolder
    target = FolderTarget()
