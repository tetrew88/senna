"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.filePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_filePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FilePathUpdated
    target = FileTarget()
