"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderSourceNameUpdated
    target = FolderTarget()
