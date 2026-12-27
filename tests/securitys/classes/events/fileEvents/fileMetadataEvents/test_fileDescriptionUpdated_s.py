"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileDescriptionUpdated
    target = FileTarget()
