"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedSaveApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveApplication
    target = ApplicationTarget()
