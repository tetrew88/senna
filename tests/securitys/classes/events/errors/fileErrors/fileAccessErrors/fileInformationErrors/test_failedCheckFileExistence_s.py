"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileExistence
    target = FileTarget()
