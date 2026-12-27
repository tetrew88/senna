"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileExtraDataUpdated
    target = FileTarget()
