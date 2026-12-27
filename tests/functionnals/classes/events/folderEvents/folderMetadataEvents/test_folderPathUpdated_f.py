"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderPathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderPathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderPathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderPathUpdated
    target = FolderTarget()
