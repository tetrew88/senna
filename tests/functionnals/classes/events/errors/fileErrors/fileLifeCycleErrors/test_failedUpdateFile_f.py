"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFile
    target = FileTarget()
