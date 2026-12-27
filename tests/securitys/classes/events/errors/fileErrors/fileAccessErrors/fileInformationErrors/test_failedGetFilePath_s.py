"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFilePath
    target = FileTarget()
