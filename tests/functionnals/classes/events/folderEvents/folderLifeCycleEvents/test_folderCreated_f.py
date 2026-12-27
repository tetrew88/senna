"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderCreated
    target = FolderTarget()
