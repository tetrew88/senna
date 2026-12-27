"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.folderLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderLifeCycleError
    target = FolderTarget()
