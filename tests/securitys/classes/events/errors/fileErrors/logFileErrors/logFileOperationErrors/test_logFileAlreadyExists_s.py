"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAlreadyExists
    target = LogFileTarget()
