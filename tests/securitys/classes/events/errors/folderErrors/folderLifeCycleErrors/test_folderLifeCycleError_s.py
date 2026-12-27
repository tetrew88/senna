"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.folderLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderLifeCycleError
    target = FolderTarget()
