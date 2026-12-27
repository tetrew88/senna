"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileDescriptionUpdated
    target = FileTarget()
