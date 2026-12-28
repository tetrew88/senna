"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedLoadApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadApplication
    target = ApplicationTarget()
