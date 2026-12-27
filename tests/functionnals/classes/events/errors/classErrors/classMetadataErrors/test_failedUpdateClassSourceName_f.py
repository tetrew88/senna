"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassSourceName
    target = MainClassTarget()
