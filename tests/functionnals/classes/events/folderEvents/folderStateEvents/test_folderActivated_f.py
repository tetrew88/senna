"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderActivated
    target = FolderTarget()
