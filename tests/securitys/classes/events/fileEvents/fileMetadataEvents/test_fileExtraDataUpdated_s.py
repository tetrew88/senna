"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileExtraDataUpdated
    target = FileTarget()
