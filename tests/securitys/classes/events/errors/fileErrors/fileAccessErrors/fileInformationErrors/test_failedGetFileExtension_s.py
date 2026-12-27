"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileExtension
    target = FileTarget()
