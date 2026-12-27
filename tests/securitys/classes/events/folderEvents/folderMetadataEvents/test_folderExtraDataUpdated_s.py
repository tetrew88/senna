"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderExtraDataUpdated
    target = FolderTarget()
