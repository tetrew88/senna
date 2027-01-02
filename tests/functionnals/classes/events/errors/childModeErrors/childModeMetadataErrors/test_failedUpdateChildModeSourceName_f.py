"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeSourceName
    target = ChildModeTarget()
