"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileCopied
    target = FileTarget()
