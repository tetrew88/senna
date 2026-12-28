"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedLoadApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadApplication
    target = ApplicationTarget()
