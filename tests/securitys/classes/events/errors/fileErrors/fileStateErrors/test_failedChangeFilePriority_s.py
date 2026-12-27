"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedChangeFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeFilePriority
    target = FileTarget()
