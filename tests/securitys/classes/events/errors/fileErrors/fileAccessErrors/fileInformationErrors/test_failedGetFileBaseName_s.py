"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileBaseName
    target = FileTarget()
