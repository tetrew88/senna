"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedDisableFolder import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableFolder_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableFolder

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableFolder
    target = FolderTarget()
