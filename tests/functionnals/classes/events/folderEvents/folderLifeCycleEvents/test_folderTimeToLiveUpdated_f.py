"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTimeToLiveUpdated
    target = FolderTarget()
