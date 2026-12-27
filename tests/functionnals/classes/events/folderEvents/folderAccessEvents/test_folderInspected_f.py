"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderInspected
    target = FolderTarget()
