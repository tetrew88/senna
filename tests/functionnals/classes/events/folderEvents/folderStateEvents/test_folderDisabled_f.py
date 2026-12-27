"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderDisabled
    target = FolderTarget()
