"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentSourceName
    target = SystemComponentTarget()
