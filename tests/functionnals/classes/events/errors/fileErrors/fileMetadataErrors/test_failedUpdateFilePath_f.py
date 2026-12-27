"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFilePath
    target = FileTarget()
