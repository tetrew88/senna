"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.filePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_filePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FilePathUpdated
    target = FileTarget()
