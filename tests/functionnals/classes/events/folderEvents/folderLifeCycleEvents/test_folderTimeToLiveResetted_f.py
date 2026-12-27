"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTimeToLiveResetted
    target = FolderTarget()
