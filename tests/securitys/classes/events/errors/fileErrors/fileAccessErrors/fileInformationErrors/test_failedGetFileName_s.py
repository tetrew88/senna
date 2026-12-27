"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileName
    target = FileTarget()
