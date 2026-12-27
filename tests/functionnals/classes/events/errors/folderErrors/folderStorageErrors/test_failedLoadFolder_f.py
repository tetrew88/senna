"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedLoadFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadFolder
    target = FolderTarget()
